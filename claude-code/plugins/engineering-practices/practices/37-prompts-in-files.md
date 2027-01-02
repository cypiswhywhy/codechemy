# Keep prompts in files

When code you write or change sends a prompt to a language model:

- Each prompt is one text file in the package's `prompts/` directory, versioned in its name
  (`tag_topics_v1.md`), so a change reads as a diff. No prompt text in modules, or in a registry
  outside git.
- Code gets a prompt only by calling its typed function in `prompts/`, which returns plain
  `system` and `user` strings, so the prompt is tied to no model client or shared library.
- One small loader in `prompts/` fills the templates and raises on a missing variable (Python:
  `jinja2` with `StrictUndefined`). It reads them as package data, not from the working directory.
- Data goes in as variables, never into the template text, where it would run as template code.
- New wording is a new version: rename the file, do not keep the old one beside it; git has it.
  A test pins each name to a hash of its text, so an edit under the old name fails.
- Key caches and stored results by the prompt's versioned name, so new wording never serves
  old answers.
- Run the prompt's eval when its wording changes. With none, say so in the summary.
- This wins over matching existing prompt constants: move the prompt you touch, and name the
  ones left in the summary. A project's documented prompt rules still come first.
