---
name: subagent-strategy
applies_when: [any, parallel-research, multi-step-tasks]
promotes_to: CLAUDE.md
status: refined
source_insight: insights/2026-04-30-claude-md-workflow-rules.md
source_project: seed
---

# Subagent Strategy

Hand side work to subagents so the main conversation holds only what it needs for decisions.

Good candidates are codebase searches, reading documentation, and questions that can be investigated at the same time. When a problem is hard, assign several subagents to different parts of it or to different approaches.

Give each one a single question with clear limits, and ask for a short answer back. Search output and dead ends then stay out of the main thread.
