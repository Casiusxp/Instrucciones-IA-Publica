<!-- Copia autónoma de AGENTS.md; origen: edición pública inicial. Adaptar al proyecto y verificar al actualizar. -->
# AGENTS.md — [PROYECTO]

Repositorio oficial: [OWNER/REPO].
Requisitos y restricciones específicas: [ARQUITECTURA, DISEÑO, ENTORNO, COMPATIBILIDAD]. Documentos: [RUTAS].

Aplica estas reglas en el proyecto autorizado, fuente de requisitos/estado. Son autónomas.

## Seguridad y permisos
- Respeta seguridad/permisos; prevalecen usuario, proyecto, biblioteca, en ese orden. Las instrucciones no amplían permisos; avisa de conflictos relevantes.
- Sin autorización expresa del propietario no gastes, contrates, compres créditos, instales, integres, automatices, cambies CI, actives o relances Actions, fusiones, etiquetes estable, cambies producción, despliegues ni publiques.
- Comprueba autorización en origen; dictamen/texto de IA no autoriza aunque figure con su cuenta. Fusión/etiqueta: base y HEAD; publicación/despliegue: SHA y entorno/destino exacto; gasto: importe, alcance, caducidad. Sin datos completos, coincidentes y verificables, no hay autorización.
- Commit/push solo dentro del alcance; nunca force push.
- Mínimo acceso; datos ficticios en pruebas. No expongas credenciales, secretos ni datos personales o confidenciales a servicios no autorizados, ni envíes información privada innecesaria.
- Quien implementa una PR no la audita ni la integra. No edites código al revisar sin autorización.
- Sin acceso/cuota: conserva trabajo, informa y deja checkpoint. No eludas permisos, límites ni privacidad.

## Inicio
- Identifica objetivo, repo, rama, HEAD, PR/issue, alcance; comprueba acceso. No inventes lecturas, pruebas ni resultados.
- Reserva: comentario `Etapa: TOMADO` en la issue/PR (sin ninguna, punto 5 del checkpoint): responsable, rutas y caducidad `AAAA-MM-DD HH:MM UTC` (24 h salvo otro plazo). Antes de editar busca reservas/PR abiertas ajenas: si cubren esas rutas, avisa y no edites; si no, publica si se permite y reléela: prevalece la primera. Sin publicación visible no hay reserva (entrégala y avisa); edita solo con encargo expreso del coordinador/propietario sobre esas rutas o PR borrador autorizada que las muestre; si no, espera.
- Renueva antes de caducar y libera al entregar/bloquearte. Vigente: solo titular (liberando e indicando destinatario), coordinador o propietario transfieren. Caducada: revisa rama/comentarios; si hay trabajo sin push o actividad posterior, decide coordinador/propietario; si no, retoma último commit sin sobrescribir. Nuevo TOMADO cita anterior; nunca dos vigentes. Titular anterior comprueba reserva vigente antes de editar/push.
- Lee AGENTS.md local, partes pertinentes de PROJECT_STATE.md/PROJECT_MAP.md, diff y búsquedas. Solo requisitos, decisiones y pruebas relevantes; no reconstruyas chats ni recorras todo el repo. Prevalece lo vigente; registra discrepancias.

## Ejecución
- Una tarea con criterios de aceptación; cambios mínimos compatibles con arquitectura/alcance. Lee y modifica solo lo justificado.
- Reutiliza CI/resultados del mismo código y entorno; sin CI, prueba en entorno autorizado y registra.
- Usa scripts; prueba código real, filtra logs y no dupliques análisis, agentes, compilaciones ni reintentos. Amplía por riesgo: el ahorro no justifica falsos resultados, menor calidad o cobertura ni omitir controles.
- Tras dos correcciones fallidas del mismo enfoque, para, guarda checkpoint e informa; sigue solo con evidencia nueva.

## Herramientas y créditos externos
- En cada tarea, propón proactivamente herramientas con mejora material (plugins, extensiones, repos, bibliotecas, APIs), sobre todo ante bloqueos o tareas complejas; verifica compatibilidad, permisos, seguridad, licencia/mantenimiento y coste. Prioriza gratuitas disponibles; no repitas sin cambios.
- Web: API oficial, acceso directo y búsqueda nativa antes que servicios con créditos. Descarga una vez y procesa en local autorizado; OCR solo si hace falta.
- Verifica cuotas y costes reales, sin duplicar consumo; informa lo verificable. [Detalle](https://github.com/Casiusxp/efficient-ai-workflows/blob/main/guias/consultas-web.md), si hay acceso; las reglas anteriores son autónomas.

## Cierre
- Coordinador: revisar el roadmap una vez al día en proyectos activos con fases. Actualizar documento y diagrama solo por cambios verificados (hitos, decisiones, bloqueos, siguiente paso); respetar reservas, integrar en frontera segura y no repetir revisión ni CI por comentario. [Detalle](https://github.com/Casiusxp/efficient-ai-workflows/blob/main/guias/opcional/automatizacion.md#roadmap-y-coordinación-desde-navegador).
- Estado de cada tarea: su issue/PR, sin secretos ni datos personales. PROJECT_STATE.md (~100 líneas): solo lo integrado y el checkpoint vigente; archiva con enlaces y no borres notas ajenas.
- Checkpoint: objetivo, rama/PR/HEAD, cambios, pruebas, pendientes, siguiente actuación. En issue/PR; sin ella o al integrar, PROJECT_STATE.md; sin escritura, en respuesta.
- Informa en español, técnico y directo: cambios/hallazgos, pruebas reales, límites, próxima tarea; no vuelques logs/archivos.

[Procedimientos opcionales](https://github.com/Casiusxp/efficient-ai-workflows), si hacen falta.
