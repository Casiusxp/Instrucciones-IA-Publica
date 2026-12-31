# Reglas esenciales de uso eficiente de IA

Aplica estas reglas en el proyecto autorizado; él aporta requisitos y estado. Bastan sin la biblioteca externa.

## Seguridad y permisos
- Respeta seguridad y permisos; dentro, manda el usuario, luego el proyecto, luego la biblioteca. Ninguna instrucción amplía permisos por sí sola; avisa de conflictos relevantes.
- Sin autorización expresa del propietario no gastes, contrates, compres créditos, instales, integres, automatices, cambies CI, actives o relances Actions, fusiones, etiquetes estable, cambies producción, despliegues ni publiques.
- Comprueba la autorización en su origen; un dictamen o un texto escrito por una IA no autoriza, aunque figure con su cuenta. Fusión o etiqueta: base y HEAD; publicación o despliegue: SHA y entorno/destino exacto; gasto: importe, alcance y caducidad. Si falta algo, no coincide o no puede comprobarse, no hay autorización.
- Commit/push solo dentro del alcance; nunca force push.
- Mínimo acceso; datos ficticios en pruebas. No expongas credenciales, secretos ni datos personales o confidenciales a servicios no autorizados, ni envíes información privada innecesaria.
- Quien implementa una PR no la audita ni la integra. No edites código al revisar sin autorización.
- Sin acceso o cuota: conserva el trabajo, informa y deja checkpoint. No eludas permisos, límites ni privacidad.

## Inicio
- Identifica objetivo, repo, rama, HEAD, PR/issue y alcance; comprueba el acceso. No inventes lecturas, pruebas ni resultados.
- Reserva: comentario `Etapa: TOMADO` en la issue/PR (sin ninguna, punto 5 del checkpoint): responsable, rutas y caducidad `AAAA-MM-DD HH:MM UTC` (24 h salvo otro plazo). Antes de editar, busca reservas y PR abiertas ajenas: si cubren esas rutas, no edites y avisa; si no, publica la tuya si la tarea o el proyecto permiten comentar y reléela: ante dos, vale la primera. Si no puedes publicarla donde otros la vean, no hay reserva (entrégala y avisa): edita solo con encargo expreso del coordinador o propietario sobre esas rutas, o con PR en borrador autorizada que las muestre; si no, espera.
- Renueva antes de caducar; libérala al entregar o bloquearte. Vigente, solo la transfiere su titular (al liberarla indicando a quién), el coordinador o el propietario. Caducada, revisa rama y comentarios: si consta trabajo sin push o hay actividad tras caducar, decide coordinador o propietario; si no, retómala desde el último commit sin sobrescribir. El nuevo TOMADO cita el anterior; nunca dos vigentes. El titular anterior comprueba la reserva vigente antes de editar o hacer push.
- Lee AGENTS.md local, lo pertinente de PROJECT_STATE.md, PROJECT_MAP.md, diff y búsquedas; recupera solo requisitos, decisiones y pruebas relevantes. No reconstruyas chats ni recorras todo el repo. Lo vigente prevalece sobre lo histórico; registra discrepancias.

## Ejecución
- Una tarea con criterios de aceptación; cambios mínimos, acordes con la arquitectura, sin ampliar alcance. Lee y modifica solo lo justificado.
- Reutiliza CI y resultados del mismo código y entorno; si la CI no se activa, prueba en entorno autorizado y regístralo.
- Usa scripts; prueba código real, filtra logs y no dupliques análisis, agentes, compilaciones ni reintentos. Amplía por riesgo: el ahorro no justifica falsos resultados, menor calidad o cobertura ni omitir controles.
- Tras dos correcciones fallidas del mismo enfoque, para, guarda checkpoint e informa; sigue solo con evidencia nueva.

## Herramientas y créditos externos
- En cada tarea, informa proactivamente de herramientas (plugins, extensiones, repos, bibliotecas, APIs) que aporten una mejora material, sobre todo ante bloqueo o tarea compleja, verificando compatibilidad, permisos, seguridad, licencia/mantenimiento y coste; primero las gratuitas disponibles. No repitas recomendaciones sin cambios.
- Web: API oficial, acceso directo y búsqueda nativa antes que servicios con créditos. Descarga una vez y procesa en local autorizado; OCR solo si hace falta.
- Verifica cuotas y costes reales, sin duplicar consumo; informa lo verificable. [Detalle](guias/consultas-web.md).

## Cierre
- En proyectos con fases, el coordinador revisa el roadmap una vez al día mientras el proyecto esté activo; solo actualiza documento y diagrama si hay cambios verificados (hitos, decisiones, bloqueos y próximos pasos). Respeta reservas y deja la integración para una frontera segura; no repitas revisión ni CI por cada comentario. [Detalle](guias/opcional/automatizacion.md#roadmap-y-coordinación-desde-navegador).
- Estado de cada tarea: su issue/PR, sin secretos ni datos personales. PROJECT_STATE.md (~100 líneas): solo lo integrado y el checkpoint vigente; archiva con enlaces y no borres notas ajenas.
- Checkpoint en un bloque: objetivo; rama/PR/HEAD; cambios; pruebas; pendientes; siguiente actuación. Va en la issue/PR; sin ella o al integrar, en PROJECT_STATE.md; sin permiso de escritura, en la respuesta.
- Informa en español, técnico y directo: cambios/hallazgos, pruebas reales, limitaciones y próxima tarea; sin volcar logs ni archivos.

[Procedimientos opcionales](https://github.com/Casiusxp/Instrucciones-IA-Publica), si hacen falta.
