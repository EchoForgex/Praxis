---
date: 2026-04-30
sources:
  - url: https://x.com/bcherny/status/2017742741636321619
    type: social-twitter
  - url: https://howborisusesclaudecode.com/
    type: web
  - url: https://github.com/dsnchz/solid-uplot/blob/5feb68e318284d717c3380803986f7b512597357/AGENTS.md
    type: github
source_project: seed
status: refined
tags: [claude-code, workflow, planning, verification, debugging, subagents]
---

# Claude Code Workflow Rules (Seed Insight)

## Where these rules come from

None of the six ideas originated with Praxis or EchoForgeX.

- **Ideas:** many of them appear in Boris Cherny's public posts on using Claude Code, mainly his thread of 31 January 2026 (first link). X could not be read directly, so the thread was read through a fan-made transcription (second link), which is not affiliated with Anthropic.
- **Structure:** the six headings come from a community CLAUDE.md template that has been copied into many public repositories. We could not identify its author. The third link is one early copy, dated 2 February 2026; we do not know that its repository is where the template began. Some copies name Cherny as the author, but we found no proof of that.

Neither source has endorsed this project. The rules and the notes below were rewritten in our own words on 30 December 2026. Earlier versions followed the template's wording closely.

## What each rule is for

### Plan Mode Default
A plan is cheap to change and half-finished code is not. The rule asks for a plan before larger work, and for a fresh plan when the first one turns out to be wrong.

### Subagent Strategy
Everything a session reads takes up room in its context. A subagent can do the reading elsewhere and return only its conclusion.

### Self-Improvement Loop
Corrections made in conversation end with the session. A file in the project gives the next session a way to see them.

### Verification Before Done
Code can look correct and still fail. The rule asks for evidence first, then for a critical read of the diff.

### Demand Elegance (Balanced)
The first working version is written before the problem is fully understood. A second look can use what was learned along the way. "Balanced" is the limit: a small fix does not need a redesign.

### Autonomous Bug Fixing
An error message or a failing test often contains enough to start an investigation, so the agent should begin there and not with a question to the user.

## Files the rules use

- `tasks/lessons.md` holds the corrections recorded for one project.
- `tasks/todo.md` can hold the working plan for the current session.
