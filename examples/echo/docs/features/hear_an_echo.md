# Hear an echo

Accepted for this worked example. See [vocabulary](../product.md), [E1–E3](../behavior.md) and the [executable examples](../../specs/echo.feature).

A learner at 170 metres expects half a second. That only gets sound to the wall. Count the return path too. Keep the last successful clap when the learner tries an impossible distance. Reopening is a read.

For a follow-up, investigate how to teach the round trip visually. A suggested animation has no accepted behavior yet.

## Handoff

Run `make example` from the repository root. [The first revision](https://github.com/ashevt/bdd-template/commit/4a09b3ba1eeebedd0be08e22d41439e5d01c1ad8) reported 0.5 seconds. [The fixed revision](https://github.com/ashevt/bdd-template/commit/d47dd67dc06ab9087249d528abd93fb1cf42cf45) reported 1 second for the same clap. All four scenarios passed. This covers the in-memory lesson only. [Reproduce the change](../../README.md) without changing the product.
