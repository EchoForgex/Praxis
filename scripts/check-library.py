#!/usr/bin/env python3
"""Check that every rule can be found, rules/index.md matches the rules, and skills are valid.

Usage: python3 scripts/check-library.py [library_path]   (default: this repo)

Fails (exit 1) when:
  - a rule uses an applies_when tag that the signal table in discover-rules lacks
  - a refined rule has no applies_when tags
  - /refine-insight offers a tag that the table lacks
  - rules/index.md is missing a refined rule, lists one that is not refined, or
    has different tags or a different summary (a shortened summary is accepted)
  - a skill has no description, or its name differs from its file name
"""
import re
import sys
from pathlib import Path


def parse(path):
    """Return (frontmatter dict, first non-empty, non-heading body line)."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return {}, ""
    fields = dict(re.findall(r"^(\w+):[ \t]*(.*)$", match[1], re.M))
    # applies_when may also be written as a YAML block list
    block = re.search(r"^applies_when:[ \t]*\n((?:[ \t]*-[ \t]+.*(?:\n|$))+)", match[1], re.M)
    if block:
        fields["applies_when"] = ",".join(re.findall(r"-[ \t]+(.*)", block[1]))
    body = [l.strip() for l in match[2].splitlines() if l.strip() and not l.startswith("#")]
    return fields, body[0] if body else ""


def split_tags(value):
    return [t.strip(" \"'") for t in value.strip("[] ").split(",") if t.strip(" \"'")]


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    skills = root / ".claude" / "skills"
    problems = []

    table = {"any"}  # discover-rules always includes `any`
    for line in (skills / "discover-rules.md").read_text(encoding="utf-8").splitlines():
        cells = line.strip().strip("|").split("|")
        if line.startswith("|") and len(cells) == 2:
            table.update(re.findall(r"`([^`]+)`", cells[1]))

    refine = (skills / "refine-insight.md").read_text(encoding="utf-8")
    taxonomy = refine.split("### applies_when taxonomy")[1].split("\n### ")[0]
    for line in taxonomy.splitlines():
        if line.startswith("`"):
            for tag in re.findall(r"`([^`]+)`", line):
                if tag not in table:
                    problems.append(f"refine-insight offers tag '{tag}', which the discover-rules table lacks")

    skill_files = sorted(skills.glob("*.md"))
    for path in skill_files:
        fields, _ = parse(path)
        if fields.get("name") != path.stem:
            problems.append(f"skill {path.name}: name in the frontmatter differs from the file name")
        if not fields.get("description"):
            problems.append(f"skill {path.name}: no description")

    index = {}
    for line in (root / "rules" / "index.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|", 3)]
        if len(cells) == 4 and cells[1].startswith("rules/"):
            index[cells[1]] = cells

    count = 0
    for path in sorted((root / "rules").glob("*.md")):
        if path.name == "index.md":
            continue
        count += 1
        name = f"rules/{path.name}"
        fields, summary = parse(path)
        tags = split_tags(fields.get("applies_when", ""))
        for tag in tags:
            if tag not in table:
                problems.append(f"{name}: tag '{tag}' is not in the discover-rules table")

        status = fields.get("status")
        source = root / fields.get("source_insight", "")
        if not status and source.is_file():
            status = parse(source)[0].get("status")
        row = index.pop(name, None)
        if status != "refined":
            if row:
                problems.append(f"{name}: in the index but not refined")
            continue
        if not tags:
            problems.append(f"{name}: refined but has no applies_when tags")
        if not row:
            problems.append(f"{name}: refined but not in the index")
            continue
        if row[0] != fields.get("name"):
            problems.append(f"{name}: index name differs from the rule")
        if split_tags(row[2]) != tags:
            problems.append(f"{name}: index tags differ from the rule")
        if not row[3] or not summary.startswith(row[3]):
            problems.append(f"{name}: index summary differs from the rule")
    problems += [f"{name}: in the index but the file does not exist" for name in index]

    for problem in problems:
        print(f"FAIL {problem}")
    print(f"{count} rules and {len(skill_files)} skills checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
