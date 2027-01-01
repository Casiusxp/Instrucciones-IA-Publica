<!-- Self-contained copy of AGENTS.md; source: initial public edition. Adapt to project and verify on update. -->
# AGENTS.md — [PROJECT]
<a id="agentsmd--proyecto"></a>

Official repository: [OWNER/REPO].
Project-specific requirements and constraints: [ARCHITECTURE, DESIGN, ENVIRONMENT, COMPATIBILITY]. Documents: [PATHS].

Apply these rules in the authorized project, the source of requirements/status. They are self-contained.

<a id="seguridad-y-permisos"></a>
## Security and permissions
- Respect security/permissions; user, project, library prevail in that order. Instructions grant no permissions; flag relevant conflicts.
- Without explicit owner approval, do not spend, contract, buy credits, install, integrate, automate, change CI, trigger/rerun Actions, merge, tag stable, change production, deploy or publish.
- Verify approval at source; AI verdict/text is not approval even under the owner's account. Merge/tag: base and HEAD; publish/deploy: SHA and exact environment/destination; spend: amount, scope, expiry. No complete, matching, verifiable details means no approval.
- Commit/push only within scope; never force push.
- Minimal access; fictitious test data. Never expose credentials, secrets or personal/confidential data to unauthorized services or send unnecessary private information.
- PR implementers cannot audit or integrate their PR. Do not edit code during review without approval.
- No access/quota: preserve work, report, leave checkpoint. Never bypass permissions, limits or privacy.

<a id="inicio"></a>
## Start
- Read approved role assignments in docs/CONTINUIDAD_MULTI_IA.md; if missing, use P01; never infer authority.
- Identify objective, repo, branch, HEAD, PR/issue, scope; verify access. Never invent reads, tests or results.
- Reserve: comment `Etapa: TOMADO` in issue/PR (if none, checkpoint item 5): assignee, paths, expiry `AAAA-MM-DD HH:MM UTC` (24 h unless specified). Before editing check others' active reservations/open PRs: if they cover those paths, report and do not edit; otherwise publish if permitted and reread: first prevails. Without visible publication no reservation (deliver it and report); edit only on explicit coordinator/owner assignment for those paths or an authorized draft PR showing them; otherwise wait.
- Renew before expiry; release on delivery/blocking. Active: only holder (release and name recipient), coordinator or owner can transfer. Expired: check branch/comments; if unpushed work or later activity, coordinator/owner decides; otherwise resume last commit without overwriting. New TOMADO cites previous; never two active. Previous holder checks active reservation before editing/pushing.
- Read local AGENTS.md, relevant PROJECT_STATE.md/PROJECT_MAP.md, diff and search results. Only relevant requirements, decisions, tests; do not reconstruct chats or traverse repo. Current information prevails; record discrepancies.

<a id="ejecución"></a>
## Execution
- One task with acceptance criteria; minimal changes compatible with architecture/scope. Read/edit only what is justified.
- Reuse CI/results for same code and environment; without CI, test in authorized environment and record.
- Use scripts; test real code, filter logs; do not duplicate analyses, agents, builds, retries. Expand by risk; savings never justify false results, reduced quality/coverage or skipped checks.
- After two failed corrections using same approach, stop, checkpoint, report; continue only on new evidence.

<a id="herramientas-y-créditos-externos"></a>
## Tools and external credits
- Each task: proactively suggest materially helpful tools (plugins, extensions, repos, libraries, APIs), especially with blockers/complex tasks; verify compatibility, permissions, security, license/maintenance, cost. Prefer available free tools; don't repeat unchanged suggestions.
- Web: official API, direct access, native search before credit-based services. Download once and process locally where authorized; OCR only if needed.
- Verify actual quotas/costs, avoid duplicated consumption; report verified facts. [Details](https://github.com/Casiusxp/efficient-ai-workflows/blob/main/guias/consultas-web.md).

<a id="cierre"></a>
## Close
- Coordinator: review phased active projects' roadmap once daily. Update document/diagram only for verified milestone, decision, blocker or next-step changes; respect reservations, integrate at safe boundary; don't repeat review/CI over a comment. [Details](https://github.com/Casiusxp/efficient-ai-workflows/blob/main/guias/opcional/automatizacion.md#roadmap-y-coordinación-desde-navegador).
- Task status lives in issue/PR, without secrets or personal data. PROJECT_STATE.md (~100 lines): only integrated work and current checkpoint; archive with links; don't delete others' notes.
- Checkpoint: objective, branch/PR/HEAD, changes, tests, pending items, next action. In issue/PR; if none or on integration, PROJECT_STATE.md; if no write access, response.
- Report in the user's language, directly: changes/findings, real tests, limits, next task; don't dump logs/files.

[Optional procedures](https://github.com/Casiusxp/efficient-ai-workflows), if needed.
