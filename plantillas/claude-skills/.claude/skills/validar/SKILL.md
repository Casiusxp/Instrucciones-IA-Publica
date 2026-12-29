---
name: validar
description: Valida los cambios contra la base real reutilizando CI y ejecutando solo las pruebas necesarias. Solo cuando el usuario lo pida expresamente.
disable-model-invocation: true
argument-hint: "[rama o PR]"
---

Objetivo o nota opcional: $ARGUMENTS

1. Lee `AGENTS.md` y únicamente la sección pertinente de `PROJECT_STATE.md`, si existen. Verifica el estado contra git y GitHub; si discrepan, avisa. No crees `ESTADO.md`.
2. Base real: la de la PR (`baseRefName`). Sin PR, la que conste en `PROJECT_STATE.md` o `AGENTS.md`, contrastada con `git merge-base`. No supongas `main`; si sigue dudosa, pregunta.
3. Revisa el diff desde el merge-base, más cambios sin confirmar y archivos nuevos.
4. Consulta CI sin lanzarlo. Reutiliza un resultado correcto solo si el código probado y las pruebas pertinentes (incluidos configuración, dependencias y workflow) son idénticos a los actuales, aunque cambie el SHA. En PR, comprueba qué commit y base se probaron. Si no puedes demostrarlo, no lo reutilices.
5. Ejecuta en un entorno remoto aislado, con datos ficticios, solo las pruebas necesarias que falten, con los comandos del proyecto. Amplía la cobertura cuando exista riesgo de regresión. No alteres pruebas para que pasen.

Informa: base, reutilizado (con enlace o ID), ejecutado, sin comprobar y veredicto.

Límites: sin autorización expresa no actives ni relances Actions (tampoco mediante push o PR), no fusiones, no despliegues, no amplíes permisos ni generes gastos.
