---
name: plan-mode-default
applies_when: [any, multi-step-tasks, architectural-decisions]
promotes_to: CLAUDE.md
status: refined
source_insight: insights/2026-04-30-claude-md-workflow-rules.md
source_project: seed
---

# Plan Mode Default

Use plan mode first when a task will take three or more steps or involves a design choice.

If the work stops matching the plan, for example because an assumption was wrong or a fix broke something else, make no more edits. Return to planning and write a new plan from what you now know.

Plan how you will check the result as well as how you will build it. Name the files, behavior and edge cases involved, so that little is left to guess once coding starts.
