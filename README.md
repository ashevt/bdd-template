# BDD Template

**A project a new teammate can pick up without your chat history.**

Turn a product decision into a small executable example. Keep the reason, the code and the evidence together in Git. Bring your own stack, AI account and tools.

[Start a product](#start-a-product) · [Run the example](#run-the-example) · [Browse skills](.agents/skills/AGENTS.md) · [Upgrade a copy](UPGRADING.md)

## Start a product

1. Create a private repository from this template using **Use this template → Create a new repository** if available. Alternatively use **Code → Download ZIP**, extract it including hidden directories and run `git init -b main` in the extracted folder. Both methods give the product its own history.
2. Open the product repository in your editor or coding agent. Use [AGENTS.md](AGENTS.md) as the starting point. Claude Code imports it through [CLAUDE.md](CLAUDE.md).
3. Paste this into the first session. Replace the first line.

```text
I want to build [a product] for [a person] who needs [an outcome].
Read AGENTS.md. Help me narrow the idea to one useful interaction.
Ask about the one choice that most changes the result. Show me a concrete
example and a boundary case. Write the proposal in docs/features/.
Wait for agreement on the behavior. Then record the decision, add the
clause and run a failing example before implementing the smallest change.
Verify the result as a user and leave a handoff for a fresh session.
```

The first output should be a specific decision someone can make. For example, when two people claim the last seat, does the second person join a waitlist or get asked to try again?

## Run the example

Use Python 3.11+ and Make on macOS or Linux. The initial setup installs [Behave](https://behave.readthedocs.io/) in a local environment. No API key, database, AI subscription or hosted service is needed for the checks.

```sh
make setup
make check
```

The [Echo lesson](examples/echo/README.md) contains a real bug you can reproduce, a fix, three promises and four runnable scenarios. Its data stays outside the new product.

```gherkin
@covers_E1
Scenario: Sound travels to the wall and back
  Given a fresh lesson
  When I clap 170 metres from the wall
  Then the reported delay is 1 second
  And the only new event is an echo at 170 metres after 1 second
```

Follow [the promise](examples/echo/docs/behavior.md) → [the scenario](examples/echo/specs/echo.feature) → [the assertions](examples/echo/specs/steps/lesson_steps.py) → [the implementation](examples/echo/lesson.py).

| From the root | What you learn |
| --- | --- |
| `python3 scripts/context.py` | Which page to open next |
| `make example` | How the sample demonstrates a change |
| `make specs` | Which product clauses have passing, failing or missing examples |
| `make strict` | Whether the product has at least one example and all clauses are linked and passing |
| `make check` | Whether the template tests, tutorial and existing product examples work |

On a new copy expect **3 clauses and 4 scenarios** for Echo, followed by **0 clauses and 0 scenarios** for the product. Strict mode intentionally fails for a blank product. Run it before accepting the first slice.

<details>
<summary>Run without Make</summary>

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/check.py --example --strict
.venv/bin/python scripts/check.py
```

On Windows use `py -3 -m venv .venv` and `.venv\Scripts\python.exe`. The Python environment is for verification. Bind Gherkin steps to the actual product through its public interface. If you already have a runner, preserve the same observable checks and traceability in that tool.

</details>

## Keep the next session small

| When you need to… | Open |
| --- | --- |
| Decide what to build | [Product](docs/product.md) and [active features](docs/features/AGENTS.md) |
| Change a rule | [Contract](docs/behavior.md) and [specification guide](docs/specifications.md) |
| Revisit a trade-off | [Decisions](docs/decisions/AGENTS.md) |
| Turn a call into reusable evidence | [Control Center](control_center/AGENTS.md) |
| Design a flow or prepare an image prompt | [Design](docs/design/AGENTS.md) |
| Fix repeated friction | [Improvement guide](.agents/skills/continuous-improvement/SKILL.md) |

Invite a teammate to the product repository with the access they need. Each person can work in their own session and branch. Repository access does not share AI credentials, deployment secrets or external permissions.

**Try a cold handoff.** Commit the feature brief with its evidence. Open a fresh chat in a clean checkout and ask:

```text
Read AGENTS.md. What did we agree to, what actually works and what is
still uncertain? Cite the clause and decision. Run the smallest check
that would disprove the claim. Do not change the product.
```

If the answer depends on an old chat, repair the missing link in the repository.

---

[Method and attribution](control_center/02_index/method.md) · [Template version](TEMPLATE_VERSION) · [Example handoff](examples/echo/docs/features/hear_an_echo.md)
