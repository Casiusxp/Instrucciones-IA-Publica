# Essential rules for efficient AI use

> English translation of the [canonical Spanish AGENTS.md](../../AGENTS.md) at commit `2711120e997a27e24c86e9a25af3b689035d7501`. The Spanish source takes precedence if there is any discrepancy. This translation is a reference in this library, not a second set of rules.

Apply these rules in the authorized project, the source of requirements and status. They are self-contained.

## Security and permissions
- Respect security and permissions; the user, project and library take precedence in that order. Instructions do not extend permissions; flag relevant conflicts.
- Without the owner's explicit authorization, do not spend, contract, buy credits, install, integrate, automate, change CI, trigger or rerun Actions, merge, tag as stable, change production, deploy or publish.
- Verify authorization at its source; an AI verdict or text does not authorize anything even if it appears under the owner's account. Merge/tag: base and HEAD; publication/deployment: SHA and exact environment/destination; spending: amount, scope and expiry. Without complete, matching, verifiable details there is no authorization.
- Commit/push only within scope; never force push.
- Minimum access; fictitious test data. Do not expose credentials, secrets or personal/confidential data to unauthorized services, or send unnecessary private information.
- The implementer of a PR must not audit or integrate it. Do not edit code during review without authorization.
- No access/quota: preserve work, report and leave a checkpoint. Do not circumvent permissions, limits or privacy.

## Start
- Identify objective, repo, branch, HEAD, PR/issue, scope; verify access. Do not invent reads, tests or results.
- Reservation: comment `Etapa: TOMADO` in the issue/PR (if neither exists, checkpoint item 5): assignee, paths and expiry `YYYY-MM-DD HH:MM UTC` (24 h unless otherwise specified). Before editing, look for others' active reservations/open PRs: if they cover those paths, report and do not edit; otherwise publish if permitted and reread it: the first prevails. Without visible publication there is no reservation (deliver it and report this); edit only on explicit assignment by the coordinator/owner for those paths or an authorized draft PR showing them; otherwise wait.
- Renew before expiry and release on delivery/blocking. Active: only the holder (by releasing and naming the recipient), coordinator or owner may transfer it. Expired: check branch/comments; if there is unpushed work or later activity, the coordinator/owner decides; otherwise resume the last commit without overwriting. New TOMADO cites the previous one; never two active reservations. The previous holder checks the active reservation before editing/pushing.
- Read local AGENTS.md, relevant parts of PROJECT_STATE.md/PROJECT_MAP.md, the diff and search results. Only relevant requirements, decisions and tests; do not reconstruct chats or traverse the entire repo. Current information prevails; record discrepancies.

## Execution
- One task with acceptance criteria; minimal changes compatible with architecture/scope. Read and modify only what is justified.
- Reuse CI/results for the same code and environment; without CI, test in an authorized environment and record it.
- Use scripts; test real code, filter logs and do not duplicate analysis, agents, builds or retries. Expand based on risk: savings do not justify false results, lower quality or coverage, or skipping checks.
- After two failed corrections using the same approach, stop, save a checkpoint and report; continue only with new evidence.

## Tools and external credits
- In each task, proactively suggest tools that offer a material improvement (plugins, extensions, repos, libraries, APIs), especially with blockers or complex tasks; verify compatibility, permissions, security, license/maintenance and cost. Prioritize available free tools; do not repeat suggestions without changes.
- Web: official API, direct access and native search before services that use credits. Download once and process locally where authorized; OCR only if necessary.
- Verify real quotas and costs without duplicating consumption; report what can be verified. [Details in Spanish](../../guias/consultas-web.md).

## Close
- Coordinator: review the roadmap once a day for active projects with stages. Update document and diagram only for verified changes (milestones, decisions, blockers, next step); respect reservations, integrate at a safe boundary and do not repeat review or CI because of a comment. [Details in Spanish](../../guias/opcional/automatizacion.md#roadmap-y-coordinación-desde-navegador).
- Each task's status: its issue/PR, without secrets or personal data. PROJECT_STATE.md (~100 lines): only integrated work and current checkpoint; archive with links and do not delete others' notes.
- Checkpoint: objective, branch/PR/HEAD, changes, tests, pending items, next action. In issue/PR; if none or on integration, PROJECT_STATE.md; without write access, in the response.
- Report in Spanish, technical and direct: changes/findings, real tests, limits, next task; do not dump logs/files.

[Optional procedures](https://github.com/Casiusxp/efficient-ai-workflows), if needed.
