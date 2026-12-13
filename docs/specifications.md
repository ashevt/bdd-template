# Specification boundary

Executable scenarios in `specs/` interpret the accepted requirements in `behavior.md`. When a behavior change is agreed, update its scenario before implementing the change.

## Changing behavior

Review the contract first. With permission to change the executable specifications, write the scenarios and stop for review before implementation. Run the scenarios against the current code. Check that the failure exposes the missing behavior described by the clause. Implement the change and rerun the specifications.

## Writing scenarios

Express the scenario directly in the programming language using an embedded DSL. The code itself should tell the story.

Give each independently meaningful outcome one scenario. Name the actor and action. Start each business scenario with fresh state. Use `Given` for the relevant history or initial state and one `When` for the request. State the promise in `Then` and list the clauses it directly interprets in `Covers`, primary clause first. Only infrastructure scenarios may make several requests in the same session and database.

## What expectations check

For a command, check the response and its consequences. With CRUD, set up the data and read back the relevant state. With event sourcing, seed history with events and check the new events. Existing journal entries must be preserved. Distinguish durable events from transient effects such as changes to a browser session.

Assert only the events and fields needed to prove the outcome named in `Then`. Preserve the order of required events and allow unrelated events. When the promise forbids a particular effect, check for that effect’s absence. Require an exact or empty result only when the promise covers the entire result.

For a page, assert what the visitor can see or submit. Select an element by its purpose, then assert the properties that matter to `Then`. Use a descriptive ID for an element with a unique role on the page. Use class names that describe a repeated item's role or an observable state. Keep selectors shallow so layout and styling can change independently.

## Coverage

Validate clause references before executing the scenarios. Reject missing, unknown or duplicate clause links in business scenarios. Report the linked scenarios and their outcomes for each clause. A clause with no linked scenario appears as `NONE` and the run can still pass. A passing scenario establishes only its interpretation of a clause.
