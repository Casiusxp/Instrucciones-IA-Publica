# Prompts: integration, publication and closure
<a id="prompts-integración-publicación-y-cierre"></a>

<a id="p15-preparar-una-pr-sin-fusionar"></a>
## P15. Prepare a PR without merging

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Repository: [REPO]. Branch: [BRANCH]. Objective: [TASK].
Check HEAD, base, diff and CI status. Verify that only authorized
changes are included.
Update relevant documentation and record the IMPLEMENTADO handoff in the
issue/PR (guias/relevo.md), without editing PROJECT_STATE.md in the task branch.
Create a descriptive commit and PR only if authorized. Present summary, test
results and blockers.
Do not deploy or tag as stable.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p16-resolver-conflicto-sin-perder-trabajo"></a>
## P16. Resolve a conflict without losing work

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Resolve only the conflict between [PR/BRANCH] and [BASE].
Check both revisions and preserve other agents' legitimate changes.
Identify conflicting files; preserve both notes in PROJECT_STATE.md
if there are parallel PRs, archive resolved items and keep the current next task.
Verify the final diff against each parent.
Reuse CI only if the code/configuration are equivalent; test affected areas.
Do not overwrite others' work or merge into the main branch.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p17-desplegar-exclusivamente-en-el-entorno-autorizado"></a>
## P17. Deploy exclusively to the authorized environment

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Publish only [REPO/BRANCH/SHA] to [EXACT URL/ENVIRONMENT], when authorized.
Verify the commit, CI, hosting identity and data separation
between testing and production. Do not change other databases, domains,
branches, credentials or sites.
After deploying, check the actual SHA/version served and the main flow.
Report URL, evidence, limitations and pending user validation.
If blocked, do not create another site or reduce controls without authorization.
Do not merge or tag as stable. Authorization must specify that SHA and environment/destination.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p18-cierre-de-tarea-y-actualización-de-mapa"></a>
## P18. Close the task and update the map

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Review only the diff and results of task [ID].
Record the handoff in the issue/PR. If already integrated or there is no issue/PR,
update the single PROJECT_STATE.md checkpoint (guias/relevo.md). Without
write permission, deliver it in the response.
Update the map, TODO or decisions only if relevant information changed.
Do not repeat analyses. Preserve verifiable references.
Final report: changes or findings; tests and results; issues or blockers;
next pending task. Indicate whether it was published/merged or not.
~~~

<a id="p25-integrar-una-pr-autorizada"></a>
## P25. Integrate an authorized PR

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
You must not have implemented the PR. Verify exact base/HEAD, independent verdict and all required CI/tests. Stop for outstanding P1/P2, unresolved anomalies, missing gates or uncertain zero extra cost/rollback. The verdict never authorizes: verify owner approval at source for this candidate or an applicable private-repo opt-in class (policy linked from guias/relevo.md). No pilot-only or out-of-scope approval carries over. If authorized and all gates pass, integrate without overwriting concurrent changes; production requires separate approval. Record IA-RELEVO v1 with exact refs, approval source, class equivalence if used, and evidence.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p26-coordinar-sin-repetir-trabajo"></a>
## P26. Coordinate without repeating work

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Consult only current state and new handoffs. Before asking the owner about an important unresolved technical decision or material blocker, use the decision council (EAIW docs/decision-council.md); skip routine or already settled decisions. Continue authorized green and equivalent yellow work only under P25 and all applicable gates; ask only for outstanding new decisions and required approvals. Emergency containment/notification must not wait. Coordinate the next eligible assignment; do not repeat reports/tests or block unrelated authorized work. Coordination grants no permission; never bypass merge, publication, spending or platform authorization.
~~~

<a id="p19-validación-funcional-antes-de-declarar-estable"></a>
## P19. Functional validation before declaring stable

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Review [VERSION/COMMIT/ENVIRONMENT] against [ACCEPTANCE CRITERIA].
First confirm that the environment serves the correct revision and that current
tests cover the code. Validate real flows, responsive behavior, persistence
and regressions according to requirements, without touching real data without permission.
Separate automated validation, emulated browser and physical device.
List pending user checks. Do not tag as stable or publish to
production until expressly approved.
~~~
