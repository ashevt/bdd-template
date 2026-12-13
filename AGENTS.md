# Progressive disclosure

Always run `docs/tools/tree.py` at the start. Use `docs/tools/outline.py` for the table of contents of large Markdown files, then read the relevant lines. Before changing documentation read `document_writing.md`.

Read `product.md` for the product vision and concepts, `behavior.md` for the accepted contract and `piecemeal_growth.md` for how we decide what deserves to change.

Work from the product vision to the relevant clause, its executable specifications and the implementation. Resolve open questions about the intended behavior with the people responsible for the product. Read `specifications.md` when working on specifications.

Do not touch tests or executable specs without explicit permission for the kind being changed. Tests and specs are requirements. When proposing one, explain the behavior it would freeze and its coupling to implementation.

Do not treat questions as permission to make changes.

Use lowercase words separated by underscores in filenames and directories we control. Preserve conventional special filenames, structured dates, and tool-defined formats.

Open `records/` only when explicitly instructed.
