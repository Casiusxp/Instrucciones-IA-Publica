# Prompts: desarrollo, depuración y auditoría

Cada bloque puede copiarse suelto: exige un AGENTS.md local autónomo (sin él, [P01](general.md)).

## P07. Desarrollo focalizado

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Repositorio/rama/PR: [DATOS]. Tarea: [CAMBIO CONCRETO].
Criterios de aceptación: [LISTA]. Fuera de alcance: [LÍMITES].
Parte de [ARCHIVOS/DIFF/SÍMBOLO] y del último relevo. Conserva las decisiones aprobadas.
Registra relevo IMPLEMENTADO en la issue/PR.
Reutiliza CI válida y prueba el código real. No audites ni despliegues.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P08. Depuración sin ensayo y error

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Error: [MENSAJE/LOG RELEVANTE]. Reproducción esperada: [PASOS].
Repo/rama/SHA: [DATOS]. Localiza el punto de entrada y archivos relacionados.
Distingue síntoma, evidencia y causa raíz. Formula hipótesis verificables;
reproduce el fallo con la prueba mínima segura.
Corrige la causa, no solo el mensaje. Ejecuta prueba de regresión y las
dependencias afectadas. Si no puedes reproducirlo, registra lo comprobado
y el bloqueo.
No vuelques logs completos. Tras dos correcciones fallidas del mismo enfoque, para; sigue solo con evidencia nueva.
~~~

## P09. Auditoría independiente, sin edición

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Audita [REPO/PR] en el HEAD verificado [SHA] respecto a [BASE VALIDADA].
No puedes haber implementado esa PR.
Lee requisitos y decisiones afectados; revisa diff, dependencias y CI existente.
Comprueba criterios funcionales, seguridad, persistencia y regresión.
Indica el SHA auditado. Cada hallazgo: crítico/necesario/recomendación, archivo/línea, evidencia,
impacto y corrección. Distingue reproducido, inspección y riesgo potencial.
Reutiliza pruebas pertinentes y ejecuta solo las que aporten evidencia nueva.
Dictamen: APROBADO / APROBADO CON OBSERVACIONES / REQUIERE CAMBIOS.
Entrega relevo AUDITADO (guias/relevo.md); en la respuesta si no puedes comentar.
No modifiques código.
No publiques ni declares pruebas no ejecutadas.
~~~

## P10. Aplicar correcciones de auditoría

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Aplica solo los hallazgos autorizados [IDs], en [REPO/RAMA/PR].
Verifica commit auditado, HEAD actual y diff posterior. Si ya está corregido,
verifica en vez de repetir. Revisa código real y escribe pruebas dirigidas
para cada regresión. No incorpores recomendaciones no autorizadas.
Registra relevo IMPLEMENTADO: SHA nuevo y, por ID, cambio, evidencia y límites.
Mantén la misma rama si está autorizada.
No etiquetes.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P11. Reauditoría diferencial

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Reaudita [PR/HEAD] desde [SHA AUDITADO], usando [LISTA DE HALLAZGOS].
Comprueba únicamente correcciones y regresiones relacionadas, más cualquier
cambio nuevo que afecte al alcance. Reutiliza CI válida del código actual.
Por hallazgo: resuelto, parcial o pendiente, con evidencia.
Indica SHA reauditado, riesgos nuevos, severidad y dictamen. No repitas toda la auditoría ni modifiques código.
~~~

## P12. Pruebas reales y control de cobertura

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Comprueba los criterios [LISTA] del código real en [SHA].
Antes de ejecutar, comprueba los disparadores por rama/ruta/PR y la CI
del SHA; si no se activa, realiza pruebas en entorno autorizado o informa.
Reutiliza solo pruebas válidas.
Las pruebas deben importar módulos reales o ejecutar la interfaz real.
No dupliques la implementación dentro de tests ni confundas JSON roundtrip
con persistencia completa. Prioriza sintaxis, tests unitarios y regresiones
focalizadas; amplía a integración/E2E cuando el riesgo lo requiera.
Usa un entorno aislado. Registra comando, resultado, SHA,
cobertura efectiva y pruebas no realizadas.
Sin autorización expresa del propietario no fusiones, publiques, gastes ni actives o relances Actions (tampoco mediante push o PR); nunca hagas force push. No expongas secretos ni datos personales; prueba con datos ficticios.
~~~

## P13. Auditoría de seguridad focalizada

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Revisa [RUTAS/PR] y flujos de autenticación, permisos, persistencia y datos.
Verifica aislamiento entre usuarios, validación de entradas, parametrización
de consultas, secretos, configuración y dependencias afectadas.
No accedas a datos reales innecesarios ni uses producción para pruebas.
Clasifica por gravedad, aporta evidencia y corrección; no instales
herramientas ni edites código sin autorización. No declares una auditoría total
si el alcance es parcial.
~~~

## P14. Evaluar un modelo IA en un repositorio de pruebas

~~~text
Requiere el AGENTS.md local autónomo; si falta, para y aplica antes P01.
Usa únicamente el repositorio privado de pruebas [REPO] y datos ficticios.
Implementa [MISMO RETO ACOTADO] con [CRITERIOS] en una rama aislada.
No accedas al proyecto oficial, no gastes, publiques ni hagas push sin permiso.
Ejecuta comprobación de sintaxis y tests sobre la implementación real.
Si hay UI, verifica el flujo real en navegador cuando esté disponible.
Entrega archivos, pruebas exactas, limitaciones, tiempo y cuota visible
si se conoce. No inventes métricas. El resultado se revisará independientemente.
~~~
