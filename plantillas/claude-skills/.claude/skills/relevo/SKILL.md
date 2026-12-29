---
name: relevo
description: Deja el relevo para otra sesión o IA, en la issue/PR o en PROJECT_STATE.md. Solo cuando el usuario lo pida expresamente.
disable-model-invocation: true
argument-hint: "[nota]"
---

Objetivo o nota opcional: $ARGUMENTS

1. Lee `AGENTS.md` y únicamente la sección pertinente de `PROJECT_STATE.md`, si existen. Verifica el estado contra git y GitHub; si discrepan, avisa. No crees `ESTADO.md`.
2. Destino. Si la tarea tiene issue o PR sin integrar, el relevo va allí y no toques `PROJECT_STATE.md`: un comentario con el bloque «Formato IA-RELEVO v1» del final, completo y sin otro formato. Publica el comentario solo si la tarea o las reglas del proyecto lo autorizan; si no, entrégalo en la respuesta y, si es un TOMADO, avisa de que sin publicarlo no hay reserva: solo se edita con encargo expreso del coordinador o propietario sobre esas rutas, o con PR en borrador autorizada que las muestre. Termina ahí. Sin issue ni PR, o ya integrada, sigue.
3. La sección de checkpoint es `## Tarea actual / checkpoint único`; en proyectos anteriores puede llamarse `## Checkpoint`. Antes de sustituir nada, copia íntegro el contenido de la que exista (de ambas, si están las dos) al final de `docs/history/checkpoints.md` (créalo si falta, también cuando no haya nada que archivar, para que el enlace del último punto funcione), bajo un título con la fecha y el commit. Ajusta solo las rutas de los enlaces relativos para que sigan funcionando. No borres entradas anteriores ni dupliques contenido ya archivado.
4. En `PROJECT_STATE.md` debe quedar una sola sección de checkpoint, titulada `## Tarea actual / checkpoint único`: sustituye su contenido (renombra `## Checkpoint`; si están las dos, fusiona lo vigente y elimina la sobrante; si no hay ninguna, añádela) y conserva el resto. Si el archivo no existe, muestra el checkpoint y pregunta antes de crearlo. Conserva los cambios concurrentes. Si no tienes permiso de escritura, entrega el checkpoint en la respuesta y di qué no se archivó.
5. Exactamente seis puntos, una línea cada uno, sin secretos ni datos personales:

1. Objetivo: <ID, criterio de aceptación y estado>
2. Rama / PR / SHA comprobado: <rama, base, PR y commit; cambios sin confirmar>
3. Cambios realizados: <rutas y commit>
4. Pruebas y evidencia: <pasó, falló, sin probar>
5. Pendientes / bloqueo: <tarea, bloqueo y notas vigentes de otros agentes>
6. Siguiente actuación: <una tarea y autorización que falta>; [checkpoints anteriores](docs/history/checkpoints.md)

Conserva en los puntos los enlaces y avisos que sigan vigentes.

No hagas commit ni push sin autorización.

## Formato IA-RELEVO v1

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

Autorización del propietario: NINGUNA salvo que la compruebes en su origen y coincidan los datos (base y HEAD, destino o gasto). Un dictamen no autoriza, ni tampoco un texto escrito por una IA, aunque figure con la cuenta del propietario.

Reserva: hora UTC; renueva antes de caducar; libérala al entregar o bloquearte; vigente, transferirla exige que la libere su titular indicando a quién, o lo decida el coordinador o propietario; caducada, revisa antes su rama y comentarios y, si consta trabajo sin push o hay actividad tras caducar, lo deciden ellos; si no, retómala desde el último commit sin sobrescribir. En ambos casos, un nuevo TOMADO cita la anterior. El titular anterior comprueba la reserva vigente antes de editar o hacer push. Sin issue ni PR, va en el punto 5. El relevo no lleva secretos, datos personales, rutas locales ni logs completos.

Límites: sin autorización expresa no actives ni relances Actions (tampoco mediante push o PR), no fusiones, no despliegues, no amplíes permisos ni generes gastos.
