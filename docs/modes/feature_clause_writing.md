# Mode: Feature Clause Writing

## Document

- `product.md` defines the product concepts. `behavior.md` owns the accepted contract. Keep just enough unnumbered context beside the clauses to explain them.
- Number observable outcomes, permissions, durable rules, external interfaces, integrity boundaries, and conditional absences.
- State an absence when a current condition changes what would otherwise happen.

## Clauses

- Give each section a numbered heading such as `## W-3. Section title`. Number its requirements `W-3.1.`, `W-3.2.`, and so on. Nest a clause under another requirement when it refines that requirement, as in `W-3.3.1.`. In `Covers`, use the requirement ID without its final period, as in `Covers("W-3.3.1")`. Section headings are omitted from coverage.
- Write one coherent requirement per clause in direct product language. Separate requirements that can change independently. Keep details together when separating them would leave fragments without independent meaning.
- State a requirement once and refer to its identifier elsewhere.
- When a rule applies to every member of an established product category, state it for the category. Enumerate members only when the exact list is part of the contract.

## Executable interpretations

- In a business spec, pass the primary clause to `Covers` first. Add another identifier only when the step directly interprets that clause too.
- A clause may have several executable interpretations or none. `specifications.md` describes how to write those scenarios.

## Maintenance

- Follow `piecemeal_growth.md` when deciding which clauses to add or change. Write the contract for a present product need.
- When a requirement changes, update its clause, executable interpretations, and references together. When retiring a requirement, remove its clause and any assertion that existed only for that requirement. Git keeps the history.
