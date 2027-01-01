---
name: relevo
description: Leave a handoff for another session or AI, in the issue/PR or PROJECT_STATE.md. Only when explicitly requested by the user.
disable-model-invocation: true
argument-hint: "[note]"
---

Optional objective or note: $ARGUMENTS

1. Read `AGENTS.md` and only the relevant section of `PROJECT_STATE.md`, if present. Verify status against git and GitHub; report discrepancies. Do not create `ESTADO.md`.
2. Destination. If the task has an unintegrated issue or PR, the handoff belongs there; do not touch `PROJECT_STATE.md`: use one comment with the complete “IA-RELEVO v1 format” below and no other format. Post the comment only if the task or project rules authorize it; otherwise deliver it in the response and, if TOMADO, warn that without publication there is no reservation: edit only with an explicit coordinator/owner assignment for those paths or an authorized draft PR showing them. Stop there. If there is no issue or PR, or it is already integrated, continue.
3. The checkpoint section is `## Current task / single checkpoint`; in older projects it may be `## Tarea actual / checkpoint único` or `## Checkpoint`. Before replacing anything, copy the full content of each existing section to the end of `docs/history/checkpoints.md` (create it if missing, even if there is nothing to archive, so the final item's link works), under a heading with date and commit. Adjust only relative link paths so they still work. Do not delete earlier entries or duplicate content already archived.
4. Leave only one checkpoint section in `PROJECT_STATE.md`, titled `## Current task / single checkpoint`: replace its content (rename previous checkpoint heading; if more than one exists, combine current information and remove redundant sections; if none exists, add it) and keep the rest. If the file is absent, show the checkpoint and ask before creating it. Preserve concurrent changes. Without write permission, deliver the checkpoint in the response and say what was not archived.
5. Exactly six items, one line each, without secrets or personal data:

1. Objective: <ID, acceptance criterion and status>
2. Branch / PR / verified SHA: <branch, base, PR and commit; uncommitted changes>
3. Changes made: <paths and commit>
4. Tests and evidence: <passed, failed, untested>
5. Pending items / blocker: <task, blocker and current notes from other agents>
6. Next action: <one task and missing authorization>; [previous checkpoints](docs/history/checkpoints.md)

Keep links and warnings that remain current in these items.

Do not commit or push without authorization.

<a id="formato-ia-relevo-v1"></a>
## IA-RELEVO v1 format

```text
IA-RELEVO v1
Issue/PR: #N / enlace
Emisor: IA y rol (implementador, auditor, validador, integrador o coordinador)
Etapa: TOMADO | IMPLEMENTADO | AUDITADO | VALIDADO_CI | BLOQUEADO | INTEGRADO | VERIFICADO_ENTORNO
Reserva: (solo TOMADO) responsable; rutas afectadas; caduca AAAA-MM-DD HH:MM UTC; renueva o sustituye a (enlace)
Dictamen: APROBADO | APROBADO CON OBSERVACIONES | REQUIERE CAMBIOS | NO APLICA
Base y HEAD: SHA completos verificados
Hecho/hallazgos: resumen breve con rutas/líneas si procede
Evidencia: enlaces a pruebas, dictamen, CI; cobertura no demostrada
Autorización del propietario: NINGUNA | acción; fusión/etiqueta: base y HEAD; publicación: SHA y entorno/destino; gasto: importe, alcance y caducidad; enlace a dónde la dio
Siguiente: responsable, acción concreta, autorización que falta (si alguna)
```

Owner authorization: NINGUNA unless verified at source with matching data (exact base/HEAD, destination or spending). Private-repo opt-in merge classes require verified owner policy, matching candidate and all gates under P25; record the source and exact refs. A verdict or AI-written text never grants authorization, even under the owner's account.

Reservation: UTC time; renew before expiry; release on delivery or when blocked. To transfer an active reservation, the holder must release and name the recipient, or the coordinator or owner must decide. If expired, check its branch and comments first; if unpushed work is recorded or activity occurred after expiry, the coordinator/owner decides; otherwise resume from the last commit without overwriting. In both cases the new TOMADO cites the previous one. The previous holder checks the active reservation before editing or pushing. If no issue/PR, use checkpoint item 5. The handoff contains no secrets, personal data, local paths or complete logs.

Limits: without explicit approval do not trigger or rerun Actions (including via push or PR), merge, deploy, expand permissions or incur costs.
