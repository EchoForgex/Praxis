---
name: refine-insight
description: Enrich raw insights and their drafted rules. Fills in applies_when conditions, tags, promotes_to, and strengthens rule bodies. Advances status from raw → refined. Works on the Praxis library from any project.
---

# refine-insight

Enhance raw insight and rule files so they carry enough metadata to be used in project composition.

## Input

The user may provide:
- A specific insight file path (e.g. `insights/2026-04-30-plan-mode.md`)
- A specific rule file path (e.g. `rules/plan-mode-default.md`)
- Nothing — scan all `{library_path}/insights/` files where `status: raw` and process them in order

## Step 1 — Resolve library path

Read `~/.claude/praxis/config.md`. Extract the value of `library_path:`. Then confirm that `{library_path}/insights/` and `{library_path}/rules/` both exist.

If the config file or the value is missing, or either folder does not exist, **stop. Write nothing**, do not search for the library elsewhere, and tell the user:

> Praxis library not found: <what is missing>. Set `library_path: /absolute/path/to/Praxis` in `~/.claude/praxis/config.md`, then run this again.

Every `insights/` and `rules/` path below is inside `{library_path}`. Never read or write those folders in the current project, even if it has folders with the same names.

## Step 2 — Find targets

If a path was given, derive the paired file (insight ↔ rule via `source_insight` frontmatter).

If no path given: read all files in `{library_path}/insights/` and collect those with `status: raw`. Process one at a time — do not batch-update without user review.

## Step 3 — Read and analyze

For each target, read both the insight file and its linked rule file. Then assess:

**Insight gaps:**
- `tags: []` — empty or thin
- `applies_when` — not present on the insight (it lives on the rule, but infer from insight content)

**Rule gaps:**
- `applies_when: []` — the most critical gap; rules without this cannot be composed
- `promotes_to` — is CLAUDE.md really right, or should this become a skill?
- Rule body — is it a direct, actionable instruction? Or vague/descriptive?

## Step 4 — Propose enrichments

Using the content of both files, propose values for each gap. Use the taxonomy below for consistency.

`/discover-rules` can only match tags in the signal → tag table in `{library_path}/.claude/skills/discover-rules.md`, plus `any`. Read that table and compare every proposed `applies_when` tag with it, including tags already on the rule. Prefer tags from the table.

### applies_when taxonomy

**Project type:**
`api`, `frontend`, `cli`, `data-pipeline`, `library`, `mobile`, `infrastructure`, `fullstack`

**Team context:**
`solo`, `small-team`, `large-team`

**Maturity stage:**
`greenfield`, `active-development`, `legacy`, `hotfix`, `refactor`

**Task type:**
`multi-step-tasks`, `architectural-decisions`, `bug-reports`, `parallel-research`, `ci-failures`, `failing-tests`, `non-trivial-changes`

**Scope:**
`any` — use only when the rule genuinely applies regardless of context

### promotes_to guidance

- `CLAUDE.md` — a workflow rule; goes in a project's CLAUDE.md as a behavioral instruction
- `skill` — a procedural workflow; better expressed as a step-by-step skill file
- `both` — has both a one-line CLAUDE.md rule and a detailed skill implementation

### Rule body quality bar

A well-refined rule body:
- Opens with a direct instruction ("When X, do Y")
- Explains the reason in one sentence
- Is under 100 words
- Would not confuse a future reader who hasn't seen the original insight

If the drafted rule body is weak (vague, too long, or purely descriptive), rewrite it to meet this bar and present the rewrite for confirmation.

## Step 5 — Present and confirm

Show the user the proposed changes before writing anything:

```
Insight: insights/2026-04-30-{slug}.md
  tags:         [] → [claude-code, workflow, planning]

Rule: rules/{slug}.md
  applies_when: [] → [any, multi-step-tasks, architectural-decisions]
  promotes_to:  CLAUDE.md → CLAUDE.md  (unchanged)
  body:         (unchanged) | (rewrite proposed — see below)
```

If any `applies_when` tag is not in the `/discover-rules` table, say so here: name the tag, and offer to replace it with one from the table or to keep it and add a row for it to the table (the installed copy of `discover-rules` must then be refreshed too). Check again if the user adjusts the tags.

Wait for confirmation. If the user adjusts any values, use their version.

## Step 6 — Write changes

Update both files with confirmed values. In the insight file, advance:
```yaml
status: raw → refined
```

In the rule file, append a `changelog:` entry (create the field if absent):
```yaml
changelog:
  - YYYY-MM-DD: initial refinement
```
Use today's date. If the rule body was rewritten, note it: `YYYY-MM-DD: initial refinement, body rewritten`.

### Deprecating a rule

To deprecate a rule instead of refining it, set `status: deprecated` in the rule file's frontmatter and append a changelog entry with the reason:
```yaml
status: deprecated
changelog:
  - YYYY-MM-DD: deprecated — <reason>
```
Run `/update-index` after deprecation. Deprecated rules are excluded from the index and will not be returned by `/discover-rules`.

## Step 7 — Update index

Invoke `/update-index` to rebuild `{library_path}/rules/index.md` with the newly refined rule included. This makes the rule immediately available to `/discover-rules`.

## Step 8 — Report

After each file pair is refined:
- Confirm paths updated and new status
- Confirm index was updated, and that at least one of the rule's tags is in the `/discover-rules` table. Name any tag that is not: the rule cannot be found by it until a row is added
- Note any fields still left incomplete that need domain knowledge to fill (flag but don't block)
- If more `status: raw` files remain in the queue, ask whether to continue to the next one
