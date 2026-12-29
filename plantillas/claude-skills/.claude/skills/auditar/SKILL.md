---
name: auditar
description: Audita seguridad y regresiones del diff respecto a la base real de la rama o PR. Solo cuando el usuario lo pida expresamente.
disable-model-invocation: true
argument-hint: "[base o PR]"
---

Objetivo o nota opcional: $ARGUMENTS

1. Lee `AGENTS.md` y únicamente la sección pertinente de `PROJECT_STATE.md`, si existen. Verifica el estado contra git y GitHub; si discrepan, avisa. No crees `ESTADO.md`.
2. Base real: la de la PR (`baseRefName`). Sin PR, la que conste en `PROJECT_STATE.md` o `AGENTS.md`, contrastada con `git merge-base`. No supongas `main`; si sigue dudosa, pregunta.
3. Revisa el diff desde el merge-base, más cambios sin confirmar y archivos nuevos.
4. Busca secretos, inyecciones, fallos de validación o permisos, dependencias de riesgo y código afectado que pueda romperse.
5. Confirma cada hallazgo en el código; lo no confirmado márcalo como duda.
6. Si has implementado esta PR, dilo: tu revisión no es una auditoría independiente y el dictamen es NO APLICA.

Entrega:
- SHA auditado completo (y base). Los cambios sin confirmar no quedan cubiertos: dilo.
- Hallazgos por severidad (crítico / necesario / recomendación): archivo:línea, fallo y arreglo propuesto.
- Dictamen: REQUIERE CAMBIOS (queda algo crítico o necesario), APROBADO CON OBSERVACIONES (solo recomendaciones o límites) o APROBADO. No autoriza a fusionar ni publicar.
- Qué no revisaste.

No edites código. Publica el comentario en la PR solo si está autorizado.

Límites: sin autorización expresa no actives ni relances Actions (tampoco mediante push o PR), no fusiones, no despliegues, no amplíes permisos ni generes gastos.
