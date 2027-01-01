---
name: validar
description: Validate changes against the real base by reusing CI and running only necessary tests. Only when explicitly requested by the user.
disable-model-invocation: true
argument-hint: "[branch or PR]"
---

Optional objective or note: $ARGUMENTS

1. Read `AGENTS.md` and only the relevant section of `PROJECT_STATE.md`, if present. Verify status against git and GitHub; report discrepancies. Do not create `ESTADO.md`.
2. Actual base: the PR's base (`baseRefName`). Without a PR, use the base recorded in `PROJECT_STATE.md` or `AGENTS.md`, checked against `git merge-base`. Do not assume `main`; if still uncertain, ask.
3. Review the diff from the merge-base, including uncommitted changes and new files.
4. Consult CI without triggering it. Reuse a successful result only if the tested code and relevant tests (including configuration, dependencies and workflow) are identical to the current ones, even if the SHA changed. In a PR, check which commit and base were tested. If you cannot prove this, do not reuse it.
5. In an isolated remote environment with fictitious data, run only the missing necessary tests using the project's commands. Expand coverage when there is regression risk. Do not alter tests to make them pass.

After the last change, verify the affected criteria with only the tests required by the delta/risk; reuse evidence only for the same verified code/test/configuration/dependency/environment fingerprint. Report actual results and limits; never declare release-ready or publish without authorization.

Report: base, reused evidence (link or ID), executed tests, unchecked items and verdict.

Limits: without explicit approval do not trigger or rerun Actions (including via push or PR), merge, deploy, expand permissions or incur costs.
