---
name: autonomous-bug-fixing
applies_when: [any, bug-reports, failing-tests, ci-failures]
promotes_to: CLAUDE.md
status: refined
source_insight: insights/2026-04-30-claude-md-workflow-rules.md
source_project: seed
---

# Autonomous Bug Fixing

Treat a bug report as a request to find the cause and fix it, from start to finish.

Begin with the evidence you already have: error messages, stack traces, log output and test failures. Reproduce the problem, trace it to its cause, make the fix, and confirm the failure is gone.

Do the same when a CI run is red; the user should not have to explain the steps. Don't send back questions that the code or the logs can answer.
