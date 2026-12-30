# Praxis

A personal rule library for Claude Code. Captures developer best practices as structured, conditionally applicable rules and injects only the relevant ones at task time — no per-project CLAUDE.md configuration required.

## How it works

1. **Capture** — `/add-insight` turns any source (URL, PDF, paste, verbal) into a raw insight + draft rule files
2. **Refine** — `/refine-insight` enriches rules with `applies_when` metadata so they know when they apply
3. **Discover** — `/discover-rules` reads task context, matches against the rule index, and injects relevant rules
4. **Import** — `/import-rules` extracts rules from an existing CLAUDE.md or .cursorrules file

Rules live in one place. Any project that runs `/discover-rules` gets the applicable subset — nothing is duplicated across projects.

## Prerequisites

- [Claude Code](https://claude.ai/code) CLI

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/echoforgex/praxis ~/Development/Praxis

# 2. Create the config file
mkdir -p ~/.claude/praxis
echo "library_path: $HOME/Development/Praxis" > ~/.claude/praxis/config.md

# 3. Copy skills to user-level
for f in ~/Development/Praxis/.claude/skills/*.md; do
  name=$(basename "$f" .md)
  mkdir -p ~/.claude/skills/"$name"
  cp "$f" ~/.claude/skills/"$name"/SKILL.md
done

# 4. Add bootstrap instruction to ~/.claude/CLAUDE.md
echo "Before starting any task with 3+ steps, invoke /discover-rules with a brief task description." >> ~/.claude/CLAUDE.md
```

## Skills

| Skill | Description |
|-------|-------------|
| `/add-insight` | Capture a new insight from any source; creates raw insight + rule files |
| `/refine-insight` | Enrich a raw rule with `applies_when` metadata; advances it to `refined` |
| `/discover-rules` | Find and apply rules relevant to the current task |
| `/update-index` | Rebuild `rules/index.md` from all refined rule files |
| `/import-rules` | Extract rules from an existing CLAUDE.md or .cursorrules file |

## Directory structure

```
Praxis/
  insights/       Raw and refined insight files
  rules/          One rule file per extracted rule; index.md is auto-generated
  .claude/skills/ Skill files (install as ~/.claude/skills/<name>/SKILL.md)
  CHANGELOG.md
```

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), which explains how to add a rule and record its source. Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

To report a security problem, follow [SECURITY.md](SECURITY.md).

## Credits

The ideas in the six starter rules are not ours. Many come from Boris Cherny's public posts on using Claude Code, mainly his [thread of 31 January 2026](https://x.com/bcherny/status/2017742741636321619), which we read through a [fan-made transcription](https://howborisusesclaudecode.com/). The six headings come from a widely shared community template whose author we could not identify ([one early copy](https://github.com/dsnchz/solid-uplot/blob/5feb68e318284d717c3380803986f7b512597357/AGENTS.md)). The wording here is our own, and none of these sources has endorsed Praxis.

## Versioning

See [CHANGELOG.md](CHANGELOG.md).

## License

Praxis is open source under the [Apache License 2.0](LICENSE). Copyright 2026 EchoForgeX.
