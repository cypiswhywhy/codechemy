---
title: Claude Code plugin for engineering practices and code review
---

# Codechemy: engineering practices for Claude Code

Codechemy is a plugin for [Claude Code](https://claude.com/claude-code). It gives every session
the same engineering practices, checks the change before the agent hands back, and adds skills
for the work around the code.

**[Source code on GitHub](https://github.com/cypiswhywhy/codechemy)**

## Install

```bash
claude plugin marketplace add cypiswhywhy/codechemy && claude plugin install engineering-practices@codechemy
```

Then restart Claude Code. Prerequisites, updating and uninstalling: [Install](usage/install.md).

## What you get

- **[Practices](reference/practices.md)** in every session: understand before you change, leave
  the code smaller, ship small increments, work test-driven.
- **[Hooks](reference/hooks.md)** that print those practices and check the change when the agent
  stops.
- **[Skills](reference/skills.md)** you run on demand: `/self-review` checks your own diff,
  `/push` takes a branch to a reviewed pull request, `/maintain` audits a repository.
- **[Copilot templates](reference/copilot-templates.md)** for automated GitHub Copilot code
  review.

## Documentation

- [Visual overview](html/engineering-practices-briefing.html): what the plugin gives you, and its limits.
- [Usage](usage/README.md): install it, turn it off for one project, set up Copilot review.
- [Reference](reference/README.md): practices, hooks, skills, settings and `make` targets.
- [Internals](internals/README.md): how the plugin is built, and the decisions behind it.
