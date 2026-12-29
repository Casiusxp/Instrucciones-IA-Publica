# Prompts: proyectos, continuidad y trabajo general

Copia solo el bloque requerido. Sustituye los campos entre corchetes. Si la IA puede leer esta biblioteca, basta enlazar el archivo y especificar el título del procedimiento.

Cada bloque puede copiarse suelto: salvo P01, exige un AGENTS.md local autónomo y solo repite las barreras críticas.

## P01. Configuración inicial de un proyecto nuevo

~~~text
Proyecto: [NOMBRE / REPOSITORIO]. Objetivo: [OBJETIVO].
Si ya tiene AGENTS.md, aplícalo. Si no tiene reglas, usa plantillas/proyecto/AGENTS.template.md de
https://github.com/Casiusxp/Instrucciones-IA-Publica en el commit [SHA COMPLETO], no en main.
Inspecciona la estructura existente de forma focalizada y adapta las plantillas
AGENTS.md, PROJECT_STATE.md, PROJECT_MAP.md, TODO.md y DECISIONS.md
solo cuando falten o sea necesario. No dupliques documentos existentes.
Define módulos, criterios de aceptación, límites y primera tarea pendiente.
No desarrolles funcionalidades aún, ni cambies arquitectura, ni publiques.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
Devuelve mapa y siguiente paso.
~~~

## P02. Retomar en una sesión nueva o desde un punto concreto

Incluye el antiguo P03.

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Retoma desde [REPOSITORIO], rama [RAMA], PR [NÚMERO O NINGUNA];
commit conocido [SHA O NINGUNO]. Tarea: [ID/OBJETIVO]; módulo o ruta: [DATOS].
Abre el último relevo, [SECCIÓN DE ESTADO] y [DIFF O INCIDENCIA].
Comprueba HEAD y cambios posteriores. Registra el relevo tras verificar el resultado.
No hagas acciones fuera del alcance, no repitas trabajo validado ni reconstruyas chats.
~~~

## P04. Compactar antes del límite de cuota o de contexto

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Detén la ampliación de alcance y registra el relevo (guias/relevo.md).
Conserva trabajo no publicado y señala su ubicación/estado sin exponer secretos.
Actualiza mapa solo si cambió.
La nueva sesión debe poder retomar desde GitHub, no desde este chat.
No repitas análisis ni pruebas.
~~~

## P05. Transferir a otra IA

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Toma la tarea [ID] desde [REPO/RAMA/PR/HEAD]
partiendo de su último relevo.
Trabajo previo: [RESUMEN/EVIDENCIA]. Bloqueo: [SI EXISTE].
Tu única tarea autorizada es [OBJETIVO]. Preserva cambios concurrentes y registra resultado y siguiente actuación.
No repitas auditorías ni código ya resuelto.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P06. Priorizar tareas cuando una IA agota cuota

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Lee únicamente el estado vigente y TODO.md de [REPO], verifica PR/CI.
Clasifica pendientes por bloqueo, riesgo, dependencia y esfuerzo aproximado.
Propón una única siguiente tarea que pueda realizar [HERRAMIENTA DISPONIBLE]
sin duplicar trabajo de otros agentes. Señala accesos necesarios y criterio
de aceptación. No ejecutes cambios ni inicies tareas de pago.
~~~

## P20. Tarea general con consumo controlado

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Objetivo: [RESULTADO Y FORMATO]. Contexto mínimo: [FUENTES/ARCHIVOS].
Usa solo información relevante. Si falta un dato, búscalo en fuentes autorizadas
o indica la incertidumbre; no reconstruyas conversaciones enteras.
No hagas tareas no solicitadas. Entrega el resultado y las limitaciones
en formato directo. Si hay varias fases, registra el punto de control y
siguiente tarea en el espacio de trabajo autorizado.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P21. Búsqueda o vigilancia recurrente

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Vigila únicamente [FUENTES/ENTIDADES/PERIODO] y [CRITERIOS].
Mantén un registro estructurado de URLs, fecha de consulta, versión,
resultado y errores. Usa comprobaciones deterministas cuando sea posible;
reserva IA para interpretar contenido ambiguo y nuevos resultados.
Deduplica mediante identificadores y comparación con el último estado.
Verifica enlaces, fechas y fuente primaria antes de alertar.
No repitas alertas sin novedades; no confundas falta de acceso con ausencia
de resultado. Si falla una ejecución, recupera el intervalo pendiente.
Reporta solo cambios relevantes, incidencias y cobertura real.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P22. Documentos extensos y extracción

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Extrae [CAMPOS/CONCLUSIONES] de [DOCUMENTOS AUTORIZADOS].
Usa índice, encabezados, búsqueda y secciones relevantes; si el objetivo
requiere revisión completa (por ejemplo verificar todas las apariciones),
realízala y registra cobertura. Conserva referencias de página y sección.
No pegues documentos completos en chat; entrega resultado estructurado,
incertidumbres y fuentes. No expongas información personal innecesaria.
~~~

## P23. Producción y revisión de lotes de imágenes/datos

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Trabaja sobre el inventario [MANIFIESTO] y patrón aprobado [REFERENCIA].
Comprueba IDs, estado, dimensiones, formatos, duplicados y archivos faltantes
mediante scripts donde proceda. Usa IA para calidad visual/semántica que
no pueda comprobarse automáticamente. Procesa solo pendientes o rechazados,
en lotes acotados. No regenere elementos ya aprobados salvo error demostrado.
Conserva originales, manifiesto, resultado y excepciones. Validación antes
de integración. No consumir servicios de pago sin autorización.
~~~

## P24. Comparar herramientas o modelos

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Compara [HERRAMIENTAS] para [TAREA] usando el mismo reto, datos ficticios,
criterios y entorno cuando sea posible. Mide resultado funcional, exactitud,
pruebas reales, tiempo y cuota/coste observable. Verifica condiciones,
privacidad y límites oficiales; no extrapoles promociones a uso ilimitado.
Separa hechos medidos de estimaciones. Recomienda la herramienta más adecuada
sin contratar ni cambiar configuración de pago.
~~~
