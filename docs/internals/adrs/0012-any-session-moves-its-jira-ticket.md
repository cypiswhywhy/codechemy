# 0012. Any session that works on a Jira ticket moves its status

- **Status**: Accepted
- **Date**: 2026-12-07

## Context
With `Jira` on ([0010](0010-project-workflow-section-in-claude-md.md)), only `/apply-increment`,
`/push` and `/apply-all-increments` moved tickets. A plain session asked to implement `PROJ-42`
left the ticket where it was, so the board fell behind the code. Claude never merges, so a
session that ends with an open PR has not finished the work.

## Decision
`/kick-off` writes the instruction into the `Jira:` line, as the `Plan approval: ask` line
already does. A session that works on a ticket moves it to `start` at its first code edit,
never backward from `review` or `done`, and, as its last step, to `done`, or to `review` while
a PR awaits merge. When the user says in the same session that the PR is merged, the session
checks that `gh pr view <n>` reads `MERGED` and moves it to `done`. The key comes from the user,
else, off the default branch, from the branch name or its own commits, and must belong to the
recorded project; with none, the session leaves Jira alone without asking (`/push` still asks
once when it opens a PR). The OpenSpec apply skills and `/push` keep moving tickets themselves,
and only the apply skills move an OpenSpec change's ticket to `done`.

A Stop hook was rejected: it cannot call the Atlassian MCP tools, and it cannot tell which
ticket a session worked on.

## Consequences
- Works in any session, with no skill invoked.
- Like `Plan approval: ask`, it relies on the loaded instructions, so a session can still miss it.
- A session that finishes without a PR marks the ticket `done` even if its work is not yet
  committed, as the user asked: the session's end is taken as the work's end.
- A PR merged after the session ends leaves the ticket in `review` until a later session is told.
- Projects that recorded `Jira:` before this change get the instruction by re-running `/kick-off`.
