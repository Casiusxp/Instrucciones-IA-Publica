---
name: retomar
description: Recupera rama, estado y tarea pendiente desde el repo y GitHub sin releer chats. Solo cuando el usuario lo pida expresamente.
disable-model-invocation: true
argument-hint: "[rama, PR o issue]"
---

Objetivo o nota opcional: $ARGUMENTS

1. Lee `AGENTS.md` y únicamente la sección pertinente de `PROJECT_STATE.md`, si existen. Verifica el estado contra git y GitHub; si discrepan, avisa. No crees `ESTADO.md`.
2. Consulta `git status`, rama actual, commits recientes y la PR o issue relacionados, con su último IA-RELEVO y las reservas TOMADO vigentes. Si no hay acceso a GitHub, dilo.
3. No cambies de rama, no modifiques archivos ni descartes cambios.

Responde: rama y base, estado, tarea pendiente y siguiente paso.

Límites: sin autorización expresa no actives ni relances Actions (tampoco mediante push o PR), no fusiones, no despliegues, no amplíes permisos ni generes gastos.
