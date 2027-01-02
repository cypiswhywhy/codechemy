# 0013. Keep prompts in versioned files, in every project

- **Status**: Accepted
- **Date**: 2027-01-02

## Context
Projects that use language models keep their prompts as string constants spread over the modules
that send them, so they are hard to find, compare and change. One project also copies them into a
binary MLflow registry through a shared library, which leaves two places to edit and a history
that does not diff. The convention has to work in projects with and without that library.

Options:

- **Files in the repo, behind typed functions.** Changes show in a pull request and a revert undoes
  them. Changing a prompt needs a deploy.
- **A prompt registry** (MLflow, Langfuse). Prompts change without a deploy, and people who do not
  code can edit them. It is a second source of truth and one more service to run.
- **A prompt module in the shared library.** One implementation to fix, but every project would
  have to depend on that library.

## Decision
Practice 37 tells every session to keep each prompt in a versioned file under `prompts/`, reached
through a typed function that returns plain strings. Each project carries its own copy of the small
loader. The same developers edit the prompts and deploy the code, so a registry's gains do not
apply here. OpenAI's
[prompting guide](https://developers.openai.com/api/docs/guides/prompting) also recommends prompts
in code, and its hosted prompt objects are being retired.

## Consequences
- The rule is printed into every session, also in projects with no prompts, where its first line
  says it does not apply.
- The ninth practice took the printed text further past the 10,000 characters Claude Code accepts
  from one hook command, so the hook now prints it in two parts.
- Existing prompts move only when a change touches them, so a project can hold both layouts for a
  while.
- A fix to the loader has to be carried to each project by hand. Publishing it as a package is the
  way out if that becomes a burden.
- Revisit when people who do not deploy need to edit prompts, or prompts must change without a
  deploy.
