<a id="mapa-de-proyecto"></a>
# Project map

> Use this map to locate code without traversing the repository. Fill in actual paths; do not invent files. Do not list every file.

| ID / module | Responsibility | Entry point or symbol | Direct dependencies / data | Relevant tests |
|---|---|---|---|---|
| M01 | [FUNCTION] | [PATH#SYMBOL] | [PATHS / TABLES] | [PATH / JOB] |
| M02 | [FUNCTION] | [PATH#SYMBOL] | [PATHS / TABLES] | [PATH / JOB] |

<a id="puntos-transversales"></a>
## Cross-cutting concerns

- Startup: [PATH]
- Configuration/build: [PATH AND COMMANDS]
- Authentication/authorization: [PATH]
- Persistence/migrations: [PATH AND ENVIRONMENT, NO SECRETS]
- Responsive UI/design: [PATH]
- Validation/CI: [WORKFLOW, COMMANDS, TEST POLICY]
- Deployment: [DOCUMENTATION AND AUTHORIZED DESTINATIONS]

<a id="cómo-localizar-una-tarea"></a>
## How to locate a task
Use the module ID + symbol or path; see PROJECT_STATE.md and TODO.md.
If the map diverges from code, correct it after checking.
Update only entries affected by the change.
