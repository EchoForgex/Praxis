---
name: add-insight
description: Capture a new insight into the Praxis library, from any project. Accepts one or more sources (URLs, pasted text, local files, PDFs, or verbal descriptions). Creates a raw insight file and drafts one rule file per distinct actionable rule found.
---

# add-insight

Capture an insight into the Praxis library and draft one rule file per distinct actionable rule found in the content.

## Step 1 — Resolve library path

Read `~/.claude/praxis/config.md`. Extract the value of `library_path:`. Then confirm that `{library_path}/insights/` and `{library_path}/rules/` both exist.

If the config file or the value is missing, or either folder does not exist, **stop. Write nothing**, do not search for the library elsewhere, and tell the user:

> Praxis library not found: <what is missing>. Set `library_path: /absolute/path/to/Praxis` in `~/.claude/praxis/config.md`, then run this again.

Every `insights/` and `rules/` path below is inside `{library_path}`. Never read or write those folders in the current project. Source files the user names are still resolved from the current project.

## Step 2 — Identify all sources

The user may provide one or more sources in a single invocation. Collect all of them before fetching anything.

Each source is one of:
- **URL**: a web page, GitHub repo, YouTube video, or social post
- **Local file path**: an absolute or relative path to a file on disk (`.md`, `.txt`, `.pdf`, code files, etc.)
- **Pasted text**: raw content copied from an article, post, or document
- **Verbal**: the user described something in their own words

If multiple sources are provided, they are treated as co-sources of a single insight — all fetched and combined into one insight file.

## Step 3 — Fetch all sources

Fetch every source before proceeding. For each:

**URLs** — use WebFetch based on the domain:

| Domain | Fetch strategy |
|--------|---------------|
| `github.com` | Fetch the repo root URL; extract README content. If a CLAUDE.md or docs/ directory is mentioned, fetch those too. |
| `youtube.com` / `youtu.be` | Use `yt-dlp` to download the auto-generated transcript: `yt-dlp --write-auto-sub --sub-lang en --sub-format vtt --skip-download -o "/tmp/yt-%(id)s" <url>`. Then Read the resulting `/tmp/yt-<id>.en.vtt` file and strip VTT timestamp lines (lines matching `\d\d:\d\d` patterns) to get clean text. Also fetch the page URL with WebFetch to capture the title and description. If `yt-dlp` is not installed, fall back to WebFetch only and note the limitation. |
| `linkedin.com`, `twitter.com`, `x.com` | Fetch the URL. Note: these platforms often restrict unauthenticated content — save whatever is available and note the limitation in the insight file. |
| `reddit.com` | Fetch the post page; extract post body and visible top-level comments. |
| All other URLs | Standard WebFetch of the page content. |

**Local files** — use the Read tool:

| File type | Read strategy |
|-----------|--------------|
| `.pdf` | Use Read with the `pages` parameter if large (>10 pages). Extract key sections — skip front matter, tables of contents, and indexes unless they contain substance. |
| `.md`, `.txt` | Read the full file. |
| Code files (`.py`, `.ts`, `.go`, etc.) | Read the file; focus on comments, docstrings, and structural patterns rather than implementation details. |
| Large files (>500 lines) | Read in relevant sections — ask the user which part contains the insight if unclear. |

## Step 4 — Determine source_project

Ask the user which project this insight is associated with, OR infer it from the current working directory if obvious. If none applies, use `"none"`.

## Step 5 — Create the insight file

One insight file covers all co-sources.

File path: `{library_path}/insights/YYYY-MM-DD-{slug}.md`

- `YYYY-MM-DD`: today's date
- `{slug}`: 2–5 word kebab-case summary of the overall topic

Frontmatter:
```yaml
---
date: YYYY-MM-DD
sources:
  - url: <URL | "paste" | "verbal">
    type: <web | github | youtube | social-linkedin | social-twitter | social-reddit | pdf | local-file | paste | verbal>
source_project: <project name or "none">
status: raw
tags: []
---
```

For a single source, `sources` is still a list with one entry. For multiple co-sources, list each with its own `url` and `type`.

Body: the combined content from all sources — clearly labeled per source if multiple. Note any fetch limitations (e.g. auth wall on YouTube).

## Step 6 — Identify distinct rules

Before drafting, analyze the combined insight content and identify every distinct actionable rule it contains. A distinct rule is one that:
- Addresses a different behavior, workflow, or decision pattern
- Could stand alone without the others
- Would have a different `applies_when` profile than its siblings

There may be one rule or several. Do not force everything into one rule — capture the true granularity of the insight.

List the rules you intend to draft and their proposed slugs before writing files. If a rule is unclear, note it.

## Step 7 — Draft one rule file per distinct rule

For each rule identified in Step 6, create a separate file.

File path: `{library_path}/rules/{descriptive-slug}.md`

Use a descriptive slug specific to that rule — not the insight slug. If two rules come from the same insight, they get different, meaningful names (e.g. `codex-rescue-subagent.md` and `codex-adversarial-review.md`).

Frontmatter:
```yaml
---
name: {descriptive-slug}
applies_when: []
promotes_to: CLAUDE.md
source_insight: insights/YYYY-MM-DD-{insight-slug}.md
source_project: <project name or "none">
---
```

Body: one short paragraph. Direct instruction ("When X, do Y. Reason: Z."). Under 100 words.

For `applies_when`, use only tags from the signal → tag table in `{library_path}/.claude/skills/discover-rules.md`, plus `any`. `/discover-rules` can never match a tag that table lacks. If no tag there fits, or the content is not clear, leave `applies_when` as `[]` and flag it in the report. If the user asks for a tag the table lacks, use it and flag it in the report.

## Step 8 — Update index

Invoke `/update-index` to rebuild `{library_path}/rules/index.md`. New rules will be excluded until refined, but this keeps the index consistent.

## Step 9 — Report

Tell the user:
- Full path of the insight file created and how many sources it captured
- List of all rule files drafted with a one-line summary of each
- Any frontmatter fields left blank that need human review (especially `applies_when` and `tags`)
- Any `applies_when` tag that is not in the `/discover-rules` table: name the tag, and say the rule cannot be found by it until a row for it is added to the table
- Any fetch limitations encountered (e.g. auth wall on social platforms)
