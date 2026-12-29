# Prompts: integración, publicación y cierre

## P15. Preparar una PR sin fusionar

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Repositorio: [REPO]. Rama: [RAMA]. Objetivo: [TAREA].
Comprueba HEAD, base, diff y estado de CI. Verifica que solo se incluyan
los cambios autorizados.
Actualiza documentación pertinente y registra relevo IMPLEMENTADO en la
issue/PR (guias/relevo.md), sin editar PROJECT_STATE.md en la rama de tarea.
Crea commit descriptivo y PR solo si se autorizan. Presenta resumen, resultados
de pruebas y bloqueos.
No despliegues ni etiquetes estable.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P16. Resolver conflicto sin perder trabajo

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Resuelve únicamente el conflicto de [PR/RAMA] con [BASE].
Comprueba ambas revisiones y conserva los cambios legítimos de otros agentes.
Identifica archivos en conflicto; conserva ambas notas de PROJECT_STATE.md
si hay PR paralelas, archiva lo resuelto y mantén la siguiente tarea vigente.
Verifica el diff final respecto a cada padre.
Reutiliza CI solo si el código/configuración son equivalentes; prueba lo afectado.
No sobrescribas trabajo ajeno ni fusiones en la rama principal.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P17. Desplegar exclusivamente en el entorno autorizado

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Publica únicamente [REPO/RAMA/SHA] en [URL/ENTORNO EXACTO], cuando esté autorizado.
Verifica el commit, la CI, la identidad de alojamiento y la separación de datos
entre pruebas y producción. No cambies otras bases de datos, dominios,
ramas, credenciales ni sitios.
Tras desplegar comprueba el SHA/versión realmente servida y el flujo principal.
Informa de URL, evidencia, limitaciones y validación del usuario pendiente.
Ante bloqueo, no crees otro sitio ni reduzcas controles sin autorización.
No fusiones ni etiquetes estable. La autorización debe fijar ese SHA y entorno/destino.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P18. Cierre de tarea y actualización de mapa

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Revisa solo el diff y resultados de la tarea [ID].
Registra el relevo en la issue/PR. Si ya está integrada o no tiene issue/PR,
actualiza el checkpoint único de PROJECT_STATE.md (guias/relevo.md). Sin
permiso de escritura, entrégalo en la respuesta.
Actualiza mapa, TODO o decisiones solo si cambió información pertinente.
No repitas los análisis. Conserva referencias verificables.
Informe final: cambios o hallazgos; pruebas y resultados; incidencias o bloqueos;
siguiente tarea pendiente. Indica si se publicó/fusionó o no.
~~~

## P25. Integrar una PR autorizada

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
No debes haber implementado la PR. Verifica dictamen, CI y HEAD exactos; si faltan
pruebas, indica cuáles. El dictamen no autoriza: comprueba en su origen la
autorización del propietario para esa base y ese HEAD. Si la hay, integra sin perder cambios
concurrentes y actualiza el estado; producción requiere aprobación aparte.
Registra IA-RELEVO v1 (guias/relevo.md).
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P26. Coordinar sin repetir trabajo

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Consulta solo el estado y los relevos nuevos. Si hace falta una decisión, presenta
opciones; si hay una etapa autorizada pendiente, prepara la siguiente asignación.
No repitas informes ni pruebas.
Coordinar no autoriza: no fusiones, publiques ni gastes.
~~~

## P19. Validación funcional antes de declarar estable

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Revisa [VERSIÓN/COMMIT/ENTORNO] contra [CRITERIOS DE ACEPTACIÓN].
Confirma primero que el entorno sirve la revisión correcta y que las pruebas
vigentes cubren el código. Valida flujos reales, responsive, persistencia
y regresiones según los requisitos, sin tocar datos reales sin permiso.
Separa validación automática, navegador emulado y dispositivo físico.
Lista verificaciones pendientes del usuario. No etiquetes estable ni publiques
en producción hasta aprobación expresa.
~~~
