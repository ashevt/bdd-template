# How a promise becomes executable

Write the user's vocabulary and intent in [product](product.md). Explore alternatives in a [feature brief](features/AGENTS.md). Once the owner agrees, express each independently changeable promise in [behavior](behavior.md). Put the ID, period and promise on one line. IDs start with uppercase letters and end with a positive number. Leave a historical pointer in a decision if retiring a rule.

For example, the [Echo contract](../examples/echo/docs/behavior.md) uses E1 for round-trip timing and E2 for invalid distances. The [feature](../examples/echo/specs/echo.feature) chooses numbers that distinguish a return journey from a one-way trip.

```gherkin
@covers_E1
Scenario: Sound travels to the wall and back
  Given a fresh lesson
  When I clap 170 metres from the wall
  Then the reported delay is 1 second
  And the only new event is an echo at 170 metres after 1 second
```

## Evidence

Put a direct `@covers_ID` on each scenario or outline. List the primary clause first. Add another only when the same observation directly demonstrates it. Each outline row executes separately. A tag is navigation. The assertions establish evidence.

Use fresh state for each case. Given may seed a real history. When goes through the public operation once. Then checks observable results and any meaningful absence. Keep command outcomes, projections and full restart journeys separate. Compare only durable fields you promise. A response of 200 alone cannot establish persistence.

Use literal expected values from the agreement or an independent oracle. Avoid reproducing production logic in bindings. Use unit tests for algorithms and integration checks for storage, network boundaries and end-to-end journeys. Event history is useful when the domain has events. There is no requirement to implement event sourcing.

## Run

- `make specs` validates links and runs only product scenarios. Unlinked clauses appear as `NONE`. A blank product is explicitly reported.
- `make strict` fails on any gap or an empty product. A skipped or undefined example cannot count as a pass.
- `make example` runs Echo in isolation. `make check` runs tool tests, Echo and product checks.
- `python3 scripts/context.py docs/behavior.md` shows the relevant line ranges by heading.

Inspect failures before patching. A false expectation with a working fixture is a useful red test. An import failure, missing grant or broken setup requires repair before judging behavior. Change an expectation only when the underlying promise changes or the example misinterprets it. Preserve the original failure and the checked revision in the brief.
