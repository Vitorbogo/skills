---
name: auditing-agent-text
description: Use when asked to audit, prune, or slim down agent-facing text (AGENTS.md, CLAUDE.md, skills, cursor rules, architecture or spec docs), when agent instructions feel bloated or eat the context window, when prose rules could be lints, types, or tests, or when deciding which instructions or skills actually earn their place.
---

# Audit Unstructured Agent Text

Every line of agent-facing prose costs context on every task. Keep a line only if it states
a judgment call no code, type, lint, or test can enforce, and only if an ablation eval shows
the agent does better with it than without it.

**Scope:** every unstructured agent-facing file in the repository — `AGENTS.md`,
`CLAUDE.md`, skills, cursor rules, and architecture or spec markdown.

## 1. Inventory

List every doc, rule, and skill file with its byte size. Sort each claim it makes into one
bucket:

| Claim | Action |
|---|---|
| Restates code or types | Delete |
| Mechanically enforceable | Convert into a linter, compiler check, typed API, or test, then delete the prose |
| Irreducible judgment call | Keep as a candidate, only if concise |

## 2. Prune and enforce

1. Move enforceable rules into CI, lints, or tests first.
2. Delete the prose those checks now cover, and every claim that restates code.
3. Shrink the root instructions to only what automated checks cannot catch.

## 3. Blinded ablation eval

Run this before keeping any remaining instruction or skill.

1. **Tasks.** Pick 1–2 representative real tasks from the repository, each with an
   objective rubric and stress tests.
2. **Pre-register the prune rule** before any run. Example: drop the larger text set unless
   its median beats the smaller set by at least 2 points.
3. **Conditions.** Run 3 fresh, isolated replicates per condition, on clean commits that
   differ *only* in the text under test:

   | Condition | Text present |
   |---|---|
   | A | Full current instructions and skills |
   | B | Domain-only instructions |
   | C | Minimal root instructions only — no skills, no extra docs |

4. **Audit transcripts for leaks.** Check which files were actually opened, not just which
   sat in the system prompt.
5. **Grade blind.** Grade only the diffs and built artifacts, with branch names, SHAs, and
   notes stripped, using a separate judge model plus automated probe tests.

## 4. Report and act

Report:

- The scorecard per condition.
- Which docs and skills were never opened.
- Where extra text hurt and where it helped.

Then delete everything that fails the pre-registered prune rule.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Writing new prose for a failure the eval surfaced | Turn recurring failure modes into tests or lints, not new text |
| Choosing the prune rule after seeing results | Pre-register it before the first run |
| Conditions differ in more than the text under test | Branch each condition from the same clean commit |
| Counting a file as "used" because it was in context | Count only files the transcript shows were opened |
| Judge sees branch names or notes | Strip them; grade diffs and artifacts only |
