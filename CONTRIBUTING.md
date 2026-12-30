# Contributing to Praxis

Contributions are welcome. Praxis is a small project maintained in spare time, so there is **no promised response time**, and some suggestions will be declined to keep the library small.

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md). To report a security problem, follow [SECURITY.md](SECURITY.md) instead of opening an issue.

## What is welcome

- **Rules** that change how Claude Code works on a task, are useful beyond one project, and have a recorded source
- **Fixes** to the skills in `.claude/skills/`, the scripts and the documentation
- **Bug reports and rule suggestions**, using the issue templates

For a large change, open an issue first so you don't spend time on something that won't be merged.

## Adding a rule

### Record the source

Every rule must say where it came from. A rule links to an insight file through `source_insight`, and the insight lists its `sources`.

- If the idea came from an article, post, video or repository, give its link and name the author in the insight body.
- If you only have pasted text, look for the original. If you can't find it, say so in the insight; don't present it as your own.
- If it comes from your own experience, use `verbal` and say so.

### Write it in your own words

**Rewrite the idea in your own words. Do not copy text from the source**, in the rule or in the insight. Crediting an author does not give permission to copy their text. A short quotation is fine in an insight if it is marked as a quotation and linked.

### Steps

1. Fork the repository and create a branch.
2. Add an insight file, `insights/YYYY-MM-DD-short-name.md`:

   ```markdown
   ---
   date: 2026-01-31
   sources:
     - url: https://example.com/the-article
       type: web
   source_project: none
   status: refined
   tags: [testing]
   ---

   # Short title

   Source: "Article title" by Author Name

   What you learned from it, in your own words.
   ```

3. Add one file per rule, `rules/rule-name.md`:

   ```markdown
   ---
   name: rule-name
   applies_when: [bug-reports]
   promotes_to: CLAUDE.md
   status: refined
   source_insight: insights/2026-01-31-short-name.md
   source_project: none
   ---

   # Rule Name

   When X, do Y. Reason: Z.
   ```

   Keep the body under 100 words. Take `applies_when` tags from the signal table in [`discover-rules.md`](.claude/skills/discover-rules.md), or use `any` if the rule applies to every task.

4. Add the rule to `rules/index.md`. With the skills installed and `library_path` pointing at your clone, run `/update-index`. Without them, add the row by hand: name, file, tags separated by commas without spaces, and the first line of the rule's body.
5. Run the check. It needs Python 3 and nothing else:

   ```bash
   python3 scripts/check-library.py
   ```

`/add-insight` and `/refine-insight` can draft these files for you. Check the source and the wording yourself before you open a pull request.

## Pull requests

Keep each pull request to one topic. The same check runs on every push and pull request, and it must pass.

Praxis is licensed under the [Apache License 2.0](LICENSE), and contributions are accepted under the same license. Only submit work you have the right to contribute.
