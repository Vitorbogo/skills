---
name: thermos
description: "Launch both thermo-nuclear review subagents in parallel, then synthesize their findings. Use for thermos, double thermo review, or combined bug/security and code-quality branch audits."
disable-model-invocation: true
---

# Thermos

Run the two thermo review passes as async background subagents in parallel, then synthesize their results.

## Workflow

1. Determine the review scope from the user request, PR, current branch, or relevant changed files.
2. Gather the diff (`git diff <base>...HEAD`, default base `main`) and the full contents of the changed files, so the reviewers can evaluate the change without guessing.
3. Read both rubrics. The subagents cannot load them on their own:
   - `${CLAUDE_SKILL_DIR}/../thermo-nuclear-review/SKILL.md`
   - `${CLAUDE_SKILL_DIR}/../thermo-nuclear-code-quality-review/SKILL.md`
4. Launch both subagents in the same message with `run_in_background: true`:
   - `subagent_type: "thermos:thermo-nuclear-review-subagent"` for bugs, breakages, security, devex regressions, feature-flag leaks, and other branch-audit risks.
   - `subagent_type: "thermos:thermo-nuclear-code-quality-review-subagent"` for maintainability, structure, file-size growth, spaghetti, abstractions, and codebase-health risks.
5. Give each subagent a prompt with three sections: `### Rubric` (its own rubric, in full), `### Git / diff output`, and `### Changed file contents`. Ask it to return prioritized findings with file references and evidence.
6. After both finish, synthesize the results with findings first, deduplicated across reviewers. Weight overlapping findings more heavily, resolve disagreements with your own judgment, and keep summaries brief.

If individual background summaries are already visible to the user, do not restate them wholesale. Surface the unified verdict, the highest-signal findings, and any remaining uncertainty.
