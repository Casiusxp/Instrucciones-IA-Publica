---
name: retomar
description: Recover the branch, status and pending task from the repo and GitHub without rereading chats. Only when explicitly requested by the user.
disable-model-invocation: true
argument-hint: "[branch, PR or issue]"
---

Optional objective or note: $ARGUMENTS

1. Read `AGENTS.md` and only the relevant section of `PROJECT_STATE.md`, if present. Verify status against git and GitHub; report discrepancies. Do not create `ESTADO.md`.
2. Check `git status`, current branch, recent commits and the associated PR or issue, including its latest IA-RELEVO and active TOMADO reservations. If GitHub access is unavailable, state that.
3. Do not switch branches, edit files or discard changes.

Reply: branch and base, status, pending task and next step.

Limits: without explicit approval do not trigger or rerun Actions (including via push or PR), merge, deploy, expand permissions or incur costs.
