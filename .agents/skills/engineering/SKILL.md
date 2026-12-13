---
name: engineering
description: Use to implement a feature, fix a regression or trace a failing scenario through the product and verify a usable delivery.
---

# Deliver one complete slice

Start at the failing example and its clause. Inspect the current diff and preserve unrelated work. Follow the public entry point to the state change and read path. Check existing capabilities before adding a dependency.

- Reproduce the failure under realistic permissions and data. Name the first point where observed and expected outcomes differ. Treat a broken setup separately.
- Make the smallest complete change. Prefer the product's existing boundaries and language. Keep validation and state transitions consistent on retries. Account for older stored data if state evolves.
- Rerun the unchanged example and relevant regression tests. Verify the actual result in a fresh session where persistence matters. For a published file, download and compare the bytes. For a shared record, check what the intended second user can retrieve.
- For a UI, use [product design](../product-design/SKILL.md) and inspect the running screen before handoff. For a provider, check the intended account and execution context. Never print keys or silently fall back to a different payer.
- If blocked, save the last verified revision and the smallest missing decision. Stop retries that add no evidence. On uncertain external submission, reconcile the original request before repeating it.

Attach the checked revision, reproduction command, observations and unresolved risks to the feature. Separate local success, preview verification and production release. Verify the deployed commit before claiming delivery.
