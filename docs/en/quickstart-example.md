# Five-minute example: two AIs, one task

[Spanish version](../quickstart-example.md) · [Essential rules](AGENTS.md) · [Efficiency](efficiency.md) · [Handoff protocol](handoff.md)

This is a fictional walkthrough to read in about five minutes, not a measured execution or a savings benchmark. All code, test outcomes, SHAs, identifiers and timestamps below are illustrative. No live repository, agent, credentials, personal data or paid service is required.

## Minute 1 — Define the task once

Imagine a small inventory tool. The owner asks for empty inventory names to be rejected, with a specific error, while valid names behave as before.

- Scope: only `inventory.py` and `tests/test_inventory.py`.
- Acceptance: empty and whitespace-only names are rejected; valid names are unchanged.
- AI A implements. AI B audits independently. The owner retains merge and publication decisions.
- The owner explicitly allows local edits and focused local tests, and an isolated branch commit/push and issue comments only if those operations cannot trigger Actions. No authorization to merge, deploy, spend or trigger CI.
- In this example, the fictitious issue is #1, with no overlapping reservation or PR. The branch starts at the fictitious base SHA below.

Read local AGENTS.md, the relevant checkpoint/map sections, and these two files. No full chat history.

## Minute 2 — AI A reserves, implements and delivers

AI A publishes the following illustrative reservation before editing, rereads it, checks no earlier reservation overlaps, then works on its branch.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA A, implementador
Etapa: TOMADO
Reserva: IA A; inventory.py, tests/test_inventory.py; caduca 2030-01-02 10:00 UTC
Dictamen: NO APLICA
Base y HEAD: 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111
Hecho/hallazgos: reserva comprobada, sin solapes
Evidencia: comprobación ficticia de reservas y referencias
Autorización del propietario: cambios y pruebas locales, commit/push aislado y comentarios sin disparar Actions; autorización ficticia de la tarea #1
Siguiente: IA A, implementar y probar
```

AI A adds a minimal validation and tests the three acceptance cases. Example logic: reject a string if `not name.strip()`, without changing the value of valid names. Imagine all three focused tests pass and that the branch has a new commit. The following delivery releases the reservation.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA A, implementador
Etapa: IMPLEMENTADO
Dictamen: NO APLICA
Base y HEAD: 1111111111111111111111111111111111111111 / 2222222222222222222222222222222222222222
Hecho/hallazgos: inventory.py y tests/test_inventory.py; validación y tres casos de aceptación
Evidencia: 3/3 pruebas focales (resultado ficticio); sin CI ni regresión completa
Autorización del propietario: NINGUNA para integrar, publicar, gastar o activar CI
Siguiente: IA B, auditar HEAD exacto y el delta; sin editar
```

## Minute 3 — AI B resumes from the handoff

AI B checks that base and HEAD match, examines the two-file diff and reviews the linked evidence for the same code and environment. It does not reimplement the change or ask to paste AI A's conversation. It runs additional checks only if necessary to resolve an evidence gap or a risk, never skipping necessary validation.

If the HEAD differs, stop and establish the correct scope. If a necessary finding exists, return REQUIERE CAMBIOS; AI A reserves again and corrects it, and AI B then reviews the new delta.

## Minute 4 — AI B returns a technical verdict

Assume AI B finds no defect in the focused scope, but full regression and CI coverage remain unproven.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA B, auditor
Etapa: AUDITADO
Dictamen: APROBADO CON OBSERVACIONES
Base y HEAD: 1111111111111111111111111111111111111111 / 2222222222222222222222222222222222222222
Hecho/hallazgos: delta coherente con los tres criterios; sin cambios de código del auditor
Evidencia: evidencia focal revisada (ficticia); regresión completa y CI no demostradas
Autorización del propietario: NINGUNA
Siguiente: coordinador, pedir al propietario decisión sobre validación restante; no integrar
```

No automatic merge, publishing or CI. If the owner later authorizes a merge, an authorized integrator who did not implement the PR must verify the exact base, HEAD, evidence and authorization. Otherwise it stays pending.

## Minute 5 — Know what was avoided, not what was saved

| Without a shared handoff | With this workflow |
|---|---|
| Both agents implement or investigate the same change | One implementation, one independent audit |
| Paste both conversations and reread the entire repo | Read the scoped files, checkpoint, diff and relevant evidence |
| Rerun tests because a different AI took over | Reuse applicable evidence; add missing checks as needed |
| Treat approval as permission to merge | Wait for explicit owner authorization and verify it |

This illustrates fewer duplicate actions, not a measured token, time or cost reduction. In a real pilot, record the provider's actual quota before/after, duration, model, tests, result and comparable scope; do not infer savings from message length. See [quota control](efficiency.md#5-quota-control).

No change of stage or SHA means no new handoff comment. Without event access, check once at the start of an assigned session or on request; do not poll. The [canonical protocol](handoff.md) defines the actual gates.
