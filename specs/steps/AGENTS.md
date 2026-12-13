# Bindings

Use [the Echo bindings](../../examples/echo/specs/steps/lesson_steps.py) as a small reference. Keep fixtures on the scenario context. Name files after the capability with a `_steps.py` suffix so they cannot shadow an application module.

Test the actual product through its public function, CLI, HTTP route or UI. Set up a clean store and clean it up. Use fake services only at an explicit boundary. Never silently substitute a stub for a failed live check. Keep live purchases, messages and production changes out of routine checks.
