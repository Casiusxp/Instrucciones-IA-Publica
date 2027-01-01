# Prompts: projects, continuity and general work

Copy only the required block. Replace the bracketed fields. If the AI can read this library, linking the file and specifying the procedure title is enough.

Each block can be copied independently: except P01, it requires a self-contained local AGENTS.md and repeats only the critical safeguards.

<a id="p01-configuración-inicial-de-un-proyecto-nuevo"></a>
## P01. Initial setup of a new project

~~~text
Project: [NAME / REPOSITORY]. Objective: [OBJECTIVE].
If it already has an AGENTS.md, apply it. If it has no rules, use plantillas/proyecto/AGENTS.template.md from
https://github.com/Casiusxp/efficient-ai-workflows at commit [FULL SHA], not main.
Inspect the existing structure selectively and adapt the templates
AGENTS.md, PROJECT_STATE.md, PROJECT_MAP.md, TODO.md and DECISIONS.md
only where missing or necessary. Do not duplicate existing documents.
Use docs/CONTINUIDAD_MULTI_IA.md as the sole assignment record. Read it first; extract verified legacy prose/table fields without rewriting; show a summary and ask only missing details in five groups: owner/roles/fallbacks, repo/return channel, permissions/cost, test environments/checks/gates, existing triggers/reservations. Propose the eaiw-project-setup/1 record using plantillas/CONTINUIDAD_MULTI_IA.md; do not write or change it until owner confirms. For one AI, unavailable independent roles remain null and gates pending. Never guess identities or treat configuration as approval. A2A is optional: each AI securely authenticates its own session, verifies authorized private mailbox access, starts from task link or existing manual method, and demonstrates a correlated authored round trip before enabling; no shared credentials, login automation or direct server. Use /setup-project or docs/project-setup.md for the procedure.
Define modules, acceptance criteria, limits and the first pending task.
Do not develop features yet, change architecture or publish.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
Return the map and next step.
~~~

<a id="p02-retomar-en-una-sesión-nueva-o-desde-un-punto-concreto"></a>
## P02. Resume in a new session or from a specific point

Includes the former P03.

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Resume from [REPOSITORY], branch [BRANCH], PR [NUMBER OR NONE];
known commit [SHA OR NONE]. Task: [ID/OBJECTIVE]; module or path: [DETAILS].
Open the latest handoff, [STATE SECTION] and [DIFF OR ISSUE].
Check HEAD and subsequent changes. Record the handoff after verifying the result.
Do not take actions outside scope, repeat validated work or reconstruct chats.
~~~

<a id="p04-compactar-antes-del-límite-de-cuota-o-de-contexto"></a>
## P04. Compact before the quota or context limit

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Stop expanding the scope and record the handoff (guias/relevo.md).
Preserve unpublished work and identify its location/state without exposing secrets.
Update the map only if it changed.
The new session must be able to resume from GitHub, not from this chat.
Do not repeat analyses or tests.
~~~

<a id="p05-transferir-a-otra-ia"></a>
## P05. Hand off to another AI

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Take task [ID] from [REPO/BRANCH/PR/HEAD]
starting with its latest handoff.
Previous work: [SUMMARY/EVIDENCE]. Blocker: [IF ANY].
Your only authorized task is [OBJECTIVE]. Preserve concurrent changes and record the result and next action.
Do not repeat audits or code that has already been resolved.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p06-priorizar-tareas-cuando-una-ia-agota-cuota"></a>
## P06. Prioritize tasks when an AI runs out of quota

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Read only the current state and TODO.md of [REPO], verify PR/CI.
Classify pending tasks by blockers, risk, dependency and approximate effort.
Propose a single next task that [AVAILABLE TOOL] can perform
without duplicating other agents' work. Identify necessary access and the
acceptance criterion. Do not make changes or start paid tasks.
~~~

<a id="p20-tarea-general-con-consumo-controlado"></a>
## P20. General task with controlled consumption

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Objective: [RESULT AND FORMAT]. Minimal context: [SOURCES/FILES].
Use only relevant information. If a fact is missing, find it in authorized sources
or state the uncertainty; do not reconstruct entire conversations.
Do not perform unrequested tasks. Deliver the result and limitations
in a direct format. If there are multiple phases, record the checkpoint and
next task in the authorized workspace.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p21-búsqueda-o-vigilancia-recurrente"></a>
## P21. Recurring search or monitoring

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Monitor only [SOURCES/ENTITIES/PERIOD] and [CRITERIA].
Maintain a structured record of URLs, retrieval date, version,
result and errors. Use deterministic checks where possible;
reserve AI for interpreting ambiguous content and new results.
Deduplicate by identifiers and comparison with the latest state.
Verify links, dates and the primary source before sending alerts.
Do not repeat alerts without new information; do not confuse lack of access with absence
of results. If a run fails, recover the missed interval.
Report only relevant changes, issues and actual coverage.
Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun Actions (including via push or PR); never force-push. Do not expose secrets or personal data; test with fictitious data.
~~~

<a id="p22-documentos-extensos-y-extracción"></a>
## P22. Long documents and extraction

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Extract [FIELDS/CONCLUSIONS] from [AUTHORIZED DOCUMENTS].
Use the index, headings, search and relevant sections; if the objective
requires a full review (e.g. checking all occurrences),
perform it and record coverage. Preserve page and section references.
Do not paste complete documents into chat; deliver structured results,
uncertainties and sources. Do not expose unnecessary personal information.
~~~

<a id="p23-producción-y-revisión-de-lotes-de-imágenesdatos"></a>
## P23. Producing and reviewing batches of images/data

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Work from inventory [MANIFEST] and the approved pattern [REFERENCE].
Check IDs, status, dimensions, formats, duplicates and missing files
with scripts where appropriate. Use AI for visual/semantic quality
that cannot be checked automatically. Process only pending or rejected items
in bounded batches. Do not regenerate approved items unless an error is demonstrated.
Preserve originals, manifest, result and exceptions. Validate before
integration. Do not consume paid services without authorization.
~~~

<a id="p24-comparar-herramientas-o-modelos"></a>
## P24. Compare tools or models

~~~text
Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.
Compare [TOOLS] for [TASK] using the same challenge, fictitious data,
criteria and environment where possible. Measure functional outcome, accuracy,
real tests, time and observable quota/cost. Verify official terms,
privacy and limits; do not extrapolate promotions to unlimited use.
Separate measured facts from estimates. Recommend the most suitable tool
without subscribing or changing payment settings.
~~~
