# Documentation rules

Follow the spirit of Unix when working with documentation in `docs/` and comments.

- Document only what would surprise an experienced engineer familiar with the project’s tools.
- When updating documentation and comments, remove stale or obvious material and bring surprises up to date.
- Prefer descriptive filenames. The agent sees the documentation tree at the start of each session.
- Assume the reader can use grep and follow references. Mention a Make target or a function instead of repeating its implementation.
- Refer to a document by filename in backticks when unambiguous. Otherwise use a path relative to the repository root without a leading slash. Avoid Markdown links and `../` paths for these references.
- Do not wrap Markdown lines manually.
- Use tables only when asked.
