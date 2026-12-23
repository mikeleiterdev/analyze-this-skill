# Restructuring a skill

- Keep the entrypoint at `<skill-name>/SKILL.md`, design documentation at `<skill-name>/DESIGN.md`, conditional execution files under `<skill-name>/references/`, and bundled executables under `<skill-name>/scripts/`.
- Classify existing content: global execution rule, conditional procedure, design rationale, or unnecessary material.
- Retain global execution rules in `SKILL.md`.
- Move each substantial conditional procedure into a focused Markdown reference. Add a routing instruction to `SKILL.md` specifying its trigger and relative link.
- Prefer complete, end-to-end modules. A smaller coherent chunk also qualifies when an explicit condition selects it.
- Move design specifications, tradeoffs, historical explanations, and reasons for specific wording into `DESIGN.md`. Preserve a brief reason in runtime instructions only if omitting it would change decisions adversely.
- Remove redundant or irrelevant content. Do not replace concrete requirements with vague summaries.
- Do not create empty reference files or split short global rules merely to populate a folder.
- Do not copy reference procedures back into the entrypoint or require every reference on every invocation.
- Verify each route by considering a task that needs the reference and a task that does not. Confirm the entrypoint supplies enough information to choose correctly.
- Read every reference Markdown file and linked dependency during the audit, even though ordinary execution loads them conditionally. Repair stale links and contradictions across the affected skill group; update design records with the changes.

Example routing instruction in a Git skill:

> When creating, updating, removing, or otherwise working with Git worktrees, load `references/git-worktrees.md`.

In the target skill's `SKILL.md`, make that path a relative Markdown link to the actual procedure. Unrelated Git operations should not load the worktree procedure.
