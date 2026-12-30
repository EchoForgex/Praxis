---
name: verification-before-done
applies_when: [any]
promotes_to: CLAUDE.md
status: refined
source_insight: insights/2026-04-30-claude-md-workflow-rules.md
source_project: seed
---

# Verification Before Done

Before you call a task finished, gather evidence that the change does what was asked.

Run the tests that cover it, try the changed behavior, and look through the logs for errors. If existing behavior could be affected, compare the result with the main branch and confirm that only the intended differences appear.

Then read the diff as a demanding senior reviewer would, and fix anything they would send back. Include the evidence in your report to the user; code that looks right is not evidence.
