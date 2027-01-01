---
name: auditar
description: Audit security and regressions in the diff against the real branch or PR base. Only when explicitly requested by the user.
disable-model-invocation: true
argument-hint: "[base or PR]"
---

Optional objective or note: $ARGUMENTS

1. Read `AGENTS.md` and only the relevant section of `PROJECT_STATE.md`, if present. Verify status against git and GitHub; report discrepancies. Do not create `ESTADO.md`.
2. Actual base: the PR's base (`baseRefName`). Without a PR, use the base recorded in `PROJECT_STATE.md` or `AGENTS.md`, checked against `git merge-base`. Do not assume `main`; if still uncertain, ask.
3. Review the diff from the merge-base, including uncommitted changes and new files.
4. Look for secrets, injection, validation or permission faults, risky dependencies and affected code that might break.
5. Confirm each finding in the code; mark unconfirmed findings as uncertainty.
6. If you implemented this PR, say so: your review is not an independent audit and the verdict is NO APLICA.

Deliver:
- Complete audited SHA (and base). Uncommitted changes are not covered: say so.
- Findings by severity (critical / required / recommendation): file:line, fault and proposed fix.
- Verdict: REQUIERE CAMBIOS (critical or required work remains), APROBADO CON OBSERVACIONES (recommendations or limits only), or APROBADO. This does not authorize merging or publication.
- What you did not review.

P1/P2 findings block integration of this change only; other authorized non-overlapping, independent tasks may proceed within reservations and project limits. Keep roles separate; council agreement is not audit evidence.

Do not edit code. Post the PR comment only if authorized.

Limits: without explicit approval do not trigger or rerun Actions (including via push or PR), merge, deploy, expand permissions or incur costs.
