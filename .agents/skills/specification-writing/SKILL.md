---
name: specification-writing
description: Use when behavior is agreed, an existing rule changes, or the owner reports a bug. Trace intent to a minimal executable example and preserve earlier promises.
---

# Turn the decision into a test

Read the affected vocabulary, decision, contract and [spec conventions](../../../docs/specifications.md). Find all uses of the ID before editing.

1. Phrase the rule in the user's terms. Split promises that can vary independently. Put stable permissions, outcomes and exceptions in `docs/behavior.md`. Link the decision in the feature brief.
2. Choose a pair of cases that separate competing interpretations. For a limit of three, demonstrate the third and the fourth. If retry semantics matter, seed a prior success and issue one retry.
3. Add direct scenario tags such as `@covers_P2 @covers_P1` in priority order. Use one meaningful action. Assert the visible response and relevant durable consequences. On rejection, prove any promised absence. Avoid testing unrelated fields or generated IDs unless they are part of the agreement.
4. Bind the example through the public interface. Keep the fixture honest. Run the case before product code. Record expected and observed outcomes. If it already passes, investigate whether coverage alone was missing.
5. After implementation rerun the case and the full contract. Review the diff for weaker assertions, redefined words and missing historical cases. Hand off a reproducible check.

A bug against an existing promise needs a regression example. A competing business rule needs a decision. Keep both distinguishable.
