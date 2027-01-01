# Eficiencia de tokens, cuota y tiempo

[English](../docs/en/efficiency.md) · Español

## 1. Qué optimizar realmente

Entrada: instrucciones, historial enviado, archivos y resultados de herramientas. Salida: respuestas y, según proveedor, razonamiento. Llamadas, modelos premium, cómputo y almacenamiento pueden tener cuotas aparte. Menos texto visible no garantiza menor coste. No prometas porcentajes sin medir.

| Evitar | Sustituir por |
|---|---|
| Pegar toda la conversación anterior | Estado de proyecto versionado + checkpoint |
| Leer todos los archivos antes de empezar | Mapa, nombres de rutas, búsqueda por símbolo, diff |
| Repetir instrucciones extensas | AGENTS.md breve + módulos bajo demanda |
| Enviar todo un log o JSON enorme | Error concreto, resumen, líneas relevantes y enlace |
| Consultar toda la CI en cada vuelta | Ejecución, commit, job y pruebas relacionados |
| Rehacer una auditoría verde | Revisar cambios desde el commit auditado y regresiones |
| Preguntar por cada microdecisión | Alcance y criterios claros; resolver decisiones reversibles |
| Generar muchas variantes sin criterio | Una propuesta inicial, alternativas solo si aportan valor |
| Auditar cientos de elementos con IA | Scripts para formato, hashes, duplicados, consistencia; IA para casos ambiguos |
| Modelo más costoso para todo | Modelo económico para tareas rutinarias; razonamiento superior para problemas complejos |

## 2. Contexto mínimo y mapa

- Separa reglas, requisitos/arquitectura, estado mutable e historial. Usa rutas previsibles, módulos, IDs, encabezados, enlaces y símbolos. Consulta solo las secciones pertinentes; ver [estructura](relevo.md#archivos-del-proyecto).
- Si no encuentras una función: búsqueda exacta por nombre/error, archivos afectados y dependencias directas; ampliar progresivamente. En terminal disponible, ejemplos de solo lectura: `git status --short`, `git rev-parse HEAD`, `git diff --stat BASE...HEAD`, `git diff BASE...HEAD -- ruta`, `git log -5 --oneline`, `rg -n 'símbolo' ruta`. Adapta BASE/HEAD a referencias verificadas; no supongas que main es siempre la base.
- Evita volcar resultados completos al chat; utiliza límites/paginación y líneas relevantes. Si el primer resumen es insuficiente, inspecciona el dato original.

## 3. Ciclo de trabajo

Sigue el flujo de [AGENTS.md](../AGENTS.md). Agrupa operaciones del mismo objetivo sobre los mismos archivos, no objetivos ajenos. Para lotes grandes: inventario de IDs, patrón aprobado, aceptación automática cuando proceda y revisión de excepciones.

Si hay una alternativa más simple y ya disponible, reutilízala antes de ampliar código o dependencias. Para prácticas de cambio mínimo, mejora de instrucciones a partir de evidencia y experimentos de compresión, consulta [herramientas](herramientas.md#herramientas-seleccionadas). No recortar criterios de aceptación ni pruebas necesarias.

## 4. Recuperación de contexto

- Si el hilo crece, genera un checkpoint pequeño en GitHub. Abre otra sesión solo cuando el historial estorbe o la herramienta recomiende compactar; conversaciones nuevas también pueden perder caché útil.
- Usa compactación nativa cuando exista. No reinyectes manualmente cientos de líneas de historial.
- Al cambiar de modelo o agente: entrega rama, commit, PR, estado, prueba y tarea pendiente. Nunca envíes credenciales.
- La IA que retoma verifica primero HEAD y no repite acciones ya realizadas.

## 5. Control de cuota

Antes/después de trabajos grandes, consulta el indicador real del proveedor si está disponible. Registra fecha, herramienta/modelo, tarea, duración, cuota visible inicial/final, resultado y coste si se conoce. No confundir créditos, tokens, horas de servidor y solicitudes. Si el servicio no ofrece desglose, anotarlo en vez de inventar cifras.

Ejemplo orientativo para planificar: 60% desarrollo, 25% validación y 15% reserva. Adaptar al proyecto y al plan real; no es una medición ni una obligación.

- Prioriza modelos ligeros para extracción, documentación y cambios acotados; usa modelos fuertes/razonamiento alto selectivamente.
- Ajusta tamaño de contexto y salida al objetivo cuando la interfaz lo permita. Un límite demasiado bajo puede cortar el código o esconder riesgos.
- Usa caché de contexto cuando esté disponible: instrucciones/prefijos estables y evitar reordenar una gran cantidad de contexto sin necesidad.
- Clasifica fallos de acceso, red, cuota, modelo o servicio. Aplica la regla canónica de dos correcciones fallidas del mismo enfoque; no descartes una hipótesis nueva respaldada por evidencia.
- Si se agota la cuota: guarda checkpoint, verifica el estado remoto y distribuye solo la siguiente tarea a otra IA con acceso autorizado. No comprar crédito ni iniciar servicio facturable sin permiso.
