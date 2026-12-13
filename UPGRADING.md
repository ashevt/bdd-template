# Updating a product copy

A GitHub template creates an independent history. Product repositories receive no automatic upstream changes. Keep the starting version in [TEMPLATE_VERSION](TEMPLATE_VERSION).

1. Read the release diff in [the source repository](https://github.com/ashevt/bdd-template). Choose an exact tag or commit and make a local branch in the product. Compare the old kit, the new kit and the product. Inspect any scripts or workflow changes before running them.
2. Review reusable changes in `.agents/skills/`, `scripts/`, `tests/`, `templates/`, `examples/`, the test dependencies and CI. Take only useful changes. Merge local instructions and Make targets deliberately. Never overwrite a product's decisions, behavior, scenarios, evidence, design, source or access settings.
3. Run the old product checks and the updated checks against the same revision. Try a fresh-session handoff. Record the version, exact source revision, local exceptions and evidence. Change `TEMPLATE_VERSION` only after a full reviewed upgrade. For a selective backport leave it unchanged.
4. Commit the reviewed diff. If it breaks an existing promise, revert the upgrade commit and preserve product work.

To bring a technique back, reduce it to an anonymous example with a failing check and a small fix. Remove product identifiers, original transcripts and customer data. Check sharing rights before publishing. A new employer, project or customer should get the method without inheriting anyone else's context.
