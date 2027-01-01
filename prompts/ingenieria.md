# Prompts: development, debugging and auditing
<a id="prompts-desarrollo-depuración-y-auditoría"></a>

Each block can be copied independently: it requires a self-contained local AGENTS.md (without it, [P01](general.md)).

<a id="p07-desarrollo-focalizado"></a>
## P07. Focused development

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Repository/branch/PR: [DETAILS]. Task: [SPECIFIC CHANGE].
Acceptance criteria: [LIST]. Out of scope: [LIMITS].
Start from [FILES/DIFF/SYMBOL] and the latest handoff. Preserve approved decisions.
Record the IMPLEMENTADO handoff in the issue/PR.
Reuse valid CI and test real code. Do not audit or deploy.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
Resolve only material ambiguity using existing requirements; do not re-ask settled questions. For a nontrivial change, give a brief plan with affected files, observable acceptance criteria, tests, scope and risks; obtain approval when required.
For behavior changes and bugs, default to observing RED on unchanged code for the intended failure, then make the smallest GREEN change; refactor only if necessary. Preserve user changes. If RED is not viable, report why and the alternative evidence; do not force TDD on documentation-only changes.
~~~

<a id="p08-depuración-sin-ensayo-y-error"></a>
## P08. Debug without trial and error

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Error: [RELEVANT MESSAGE/LOG]. Expected reproduction: [STEPS].
Repo/branch/SHA: [DETAILS]. Locate the entry point and related files.
Distinguish symptom, evidence and root cause. Formulate testable hypotheses;
reproduce the failure with the smallest safe test.
Correct the cause, not just the message. Run a regression test and test the
affected dependencies. If you cannot reproduce it, record what you verified
and the blocker.
Do not dump complete logs. After two failed fixes with the same approach, stop; continue only with new evidence.
Use a focused experiment with one variable per hypothesis; discard it when evidence contradicts the cause. After two failed attempts with the same approach, stop and reframe from new evidence; do not launch blind suites.
For behavior changes and bugs, default to observing RED on unchanged code for the intended failure, then make the smallest GREEN change; refactor only if necessary. Preserve user changes. If RED is not viable, report why and the alternative evidence; do not force TDD on documentation-only changes.
~~~

<a id="p09-auditoría-independiente-sin-edición"></a>
## P09. Independent audit, without editing

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Audit [REPO/PR] at verified HEAD [SHA] against [VALIDATED BASE].
You must not have implemented that PR.
Read affected requirements and decisions; review the diff, dependencies and existing CI.
Check functional criteria, security, persistence and regression.
State the audited SHA. Each finding: critical/necessary/recommendation, file/line, evidence,
impact and correction. Distinguish reproduced findings, inspection and potential risk.
Reuse relevant tests and run only those that provide new evidence.
Verdict: APROBADO / APROBADO CON OBSERVACIONES / REQUIERE CAMBIOS.
Deliver the AUDITADO handoff (guias/relevo.md); in the response if you cannot comment.
Do not modify code.
Do not publish or claim tests that were not run.
P1/P2 findings block integration of this change only; other authorized non-overlapping, independent tasks may proceed within reservations and project limits. Keep roles separate; council agreement is not audit evidence.
~~~

<a id="p10-aplicar-correcciones-de-auditoría"></a>
## P10. Apply audit corrections

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Apply only authorized findings [IDs], in [REPO/BRANCH/PR].
Verify the audited commit, current HEAD and subsequent diff. If already fixed,
verify instead of repeating. Review real code and write targeted tests
for each regression. Do not incorporate unauthorized recommendations.
Record the IMPLEMENTADO handoff: new SHA and, by ID, change, evidence and limits.
Keep the same branch if authorized.
Do not tag.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
For behavior changes and bugs, default to observing RED on unchanged code for the intended failure, then make the smallest GREEN change; refactor only if necessary. Preserve user changes. If RED is not viable, report why and the alternative evidence; do not force TDD on documentation-only changes.
~~~

<a id="p11-reauditoría-diferencial"></a>
## P11. Differential re-audit

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Re-audit [PR/HEAD] from [AUDITED SHA], using [FINDINGS LIST].
Check only corrections and related regressions, plus any
new changes affecting the scope. Reuse valid CI for the current code.
For each finding: resolved, partial or pending, with evidence.
State the re-audited SHA, new risks, severity and verdict. Do not repeat the entire audit or modify code.
~~~

<a id="p12-pruebas-reales-y-control-de-cobertura"></a>
## P12. Real tests and coverage control

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Check criteria [LIST] against the real code at [SHA].
Before running tests, check branch/path/PR triggers and CI
for the SHA; if CI does not trigger, test in an authorized environment or report this.
Reuse only valid tests.
Tests must import real modules or execute the real interface.
Do not duplicate implementation in tests or confuse JSON round-trip
with complete persistence. Prioritize syntax, unit tests and focused
regressions; expand to integration/E2E when risk requires it.
Use an isolated environment. Record command, result, SHA,
actual coverage and tests not run.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
After the last change, verify the affected criteria with only the tests required by the delta/risk; reuse evidence only for the same verified code/test/configuration/dependency/environment fingerprint. Report actual results and limits; never declare release-ready or publish without authorization.
~~~

<a id="p13-auditoría-de-seguridad-focalizada"></a>
## P13. Focused security audit

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Review [PATHS/PR] and authentication, permissions, persistence and data flows.
Verify isolation between users, input validation, query parameterization,
secrets, configuration and affected dependencies.
Do not access unnecessary real data or use production for tests.
Classify by severity, provide evidence and correction; do not install
tools or edit code without authorization. Do not claim a full audit
if the scope is partial.
~~~

<a id="p14-evaluar-un-modelo-ia-en-un-repositorio-de-pruebas"></a>
## P14. Evaluate an AI model in a test repository

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Use only the private test repository [REPO] and fictitious data.
Implement [SAME BOUNDED CHALLENGE] with [CRITERIA] in an isolated branch.
Do not access the official project, spend, publish or push without permission.
Run syntax checks and tests against the real implementation.
If there is a UI, check the real flow in a browser when available.
Deliver files, exact tests, limitations, time and visible quota
if known. Do not invent metrics. The result will be reviewed independently.
~~~
