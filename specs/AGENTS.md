# Product examples

Start with [the contract](../docs/behavior.md) and [spec conventions](../docs/specifications.md). Store one focused capability per `.feature` file here. Bind it in [steps](steps/AGENTS.md). Use the [Echo example](../examples/echo/specs/echo.feature) for shape only.

Run `make specs` to see each clause and its examples, including gaps. Run `make strict` for acceptance. For a single failing scenario use `.venv/bin/python -m behave specs/your_feature.feature:LINE` with the actual filename and line. Rerun the whole contract before handoff.
