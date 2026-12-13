---
name: quality-review
description: Use for an independent review, acceptance check or pre-release critique. Verify the exact candidate through the user path and challenge one assumption.
---

# Review the promise and the result

Start with the original request, active clause, decision and candidate revision. Read the implementation explanation after forming one independent counterexample. A self-review must be identified as such.

1. Trace the example into the real operation. Check that the fixture cannot manufacture success, and the expected result is derived independently. If possible replay the failing revision and the fix with identical checks.
2. Try the highest-risk boundary. Examples include a second participant reopening yesterday's work, an interrupted submission, a duplicate tap or a missing permission. Use authorized test identities and synthetic data.
3. For UI work inspect the actual visual, first useful action and recovery with realistic content. A green DOM check cannot show whether the important action is discoverable. For artwork compare the final crop to the stated visual criteria.
4. Confirm requirements, docs, evidence and delivered artifact refer to the same behavior and revision. Distinguish automated checks, direct observations and unverified assumptions.

Return **ready**, **changes needed** or **blocked** with the scope of that verdict. For a defect report the smallest input, steps, expected and observed outcomes, evidence location and a way to verify the correction. Never approve a newer revision by association.
