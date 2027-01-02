#!/usr/bin/env python3
"""Tests for practices.py. Run: python3 test_practices.py

The hook is driven the way Claude Code drives it: each command registered in hooks.json gets a
JSON payload on stdin, and its stdout becomes the session's added context.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMANDS = [hook["command"]
            for group in json.loads((HERE / "hooks.json").read_text())["hooks"]["SessionStart"]
            for hook in group["hooks"] if "practices.py" in hook["command"]]
# Claude Code replaces a longer output with a 2,000-character preview: https://code.claude.com/docs/en/hooks
OUTPUT_LIMIT = 10_000
PRACTICES = sorted((HERE.parent / "practices").glob("*.md"))


def outputs(payload: str) -> list[str]:
    env = {**os.environ, "CLAUDE_PLUGIN_ROOT": str(HERE.parent)}
    procs = [subprocess.run(command, shell=True, input=payload, capture_output=True, text=True, env=env, check=False)
             for command in COMMANDS]
    for proc in procs:
        assert proc.returncode == 0, proc.stderr
    return [proc.stdout for proc in procs]


def run(cwd: Path = HERE) -> str:
    return "".join(outputs(json.dumps({"cwd": str(cwd)})))


class PracticesCase(unittest.TestCase):
    def test_each_command_stays_under_the_size_claude_code_cuts_at(self) -> None:
        for output in outputs("{}"):
            self.assertLess(len(output), OUTPUT_LIMIT)

    def test_emits_each_practice_once(self) -> None:
        output = run()
        for practice in PRACTICES:
            self.assertEqual(output.count(practice.read_text().strip()), 1, practice.name)

    def test_orders_practices_by_filename(self) -> None:
        output = run()
        positions = [output.index(p.read_text().strip().splitlines()[0]) for p in PRACTICES]
        self.assertEqual(positions, sorted(positions))

    def test_marks_the_practices_as_overriding_defaults(self) -> None:
        self.assertIn("override claude code's default behaviour", run().lower())

    def test_ranks_the_task_and_project_rules_above_the_practices(self) -> None:
        for output in outputs("{}"):
            self.assertIn("the task's own requirements and the project's documented rules come first",
                          output.split("\n\n", 1)[0].lower())

    def test_a_project_opting_out_gets_no_practices(self) -> None:
        for claude_md in ("CLAUDE.md", ".claude/CLAUDE.md"):
            with self.subTest(claude_md), tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / claude_md).parent.mkdir(exist_ok=True)
                (Path(tmp) / claude_md).write_text("# Notes\n\n<!-- engineering-practices: off -->\n")
                self.assertEqual(run(Path(tmp)), "")

    def test_the_marker_at_the_repository_root_covers_its_subdirectories(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["git", "init", "-q", tmp], check=True)
            (Path(tmp) / "CLAUDE.md").write_text("<!-- engineering-practices: off -->\n")
            (Path(tmp) / "sub").mkdir()
            self.assertEqual(run(Path(tmp) / "sub"), "")

    def test_a_payload_that_is_not_an_object_still_gets_the_practices(self) -> None:
        self.assertIn(PRACTICES[0].read_text().strip(), outputs('"x"')[0])


if __name__ == "__main__":
    unittest.main(verbosity=0 if "-q" in sys.argv else 1, argv=[a for a in sys.argv if a != "-q"])
