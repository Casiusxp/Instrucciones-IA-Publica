# Consultas web y documentos: optimización obligatoria de recursos

[English](../docs/en/guias/consultas-web.md) · Español

Complementa [AGENTS.md](../AGENTS.md), sin ampliar permisos ni sustituir requisitos del proyecto. Objetivo: máxima precisión, cobertura, seguridad y rendimiento con el mínimo consumo razonable de créditos, tokens, cuota, cómputo, tiempo y dinero.

## 1. Descubrimiento proactivo
En cada consulta o tarea, y sobre todo ante un bloqueo o una tarea compleja, evaluar si un plugin/conector, extensión de navegador, repositorio de GitHub, biblioteca abierta, API oficial, MCP, herramienta de automatización o función nativa puede mejorar materialmente el resultado. Si la hay, informar al usuario sin esperar a que lo pida. Indicar utilidad concreta, enlace oficial, disponibilidad y compatibilidad real, mantenimiento/licencia, límites, privacidad, permisos, seguridad y coste cuando proceda. No retrasar una respuesta sencilla, repetir recomendaciones sin cambios ni instalar por defecto. Preferir herramientas ya conectadas y gratuitas. Consultar [selección y configuración de herramientas](herramientas.md) solo según necesidad.

## 2. Selección de la vía de menor coste suficiente
| Operación | Primera opción | Escalado justificado |
|---|---|---|
| Boletines y datos oficiales | API oficial, HTML/XML/RSS, descarga directa | Buscador nativo para localizar fuente; extracción web especializada |
| Búsqueda general | Búsqueda nativa y fuentes primarias | TinyFish gratuito si disponible y suficiente; Firecrawl para dificultades |
| Extracción de páginas web | Acceso directo, HTML/JSON y parsing determinista | TinyFish gratuito si verificado; Firecrawl reservado para páginas complejas o extracción estructurada |
| Selectores, formularios y portales dinámicos | Navegador autorizado; Chrome con extensión de ChatGPT si disponible | TinyFish interactivo, comprobando coste; Firecrawl si encaja |
| PDF y búsqueda nominal | Descargar una vez, lector nativo, PDF.js/PyMuPDF/pdftotext en entorno autorizado | OCR local (p. ej. Tesseract) para páginas escaneadas; servicio externo solo como último recurso autorizado |
| Word, Excel y CSV | Herramientas nativas, procesamiento local (python-docx, openpyxl, Python) | [MarkItDown](opcional/markitdown.md) cuando aporte valor |
| Repositorios, datos y comparaciones | Conector GitHub, código propio, histórico y scripts | Herramientas adicionales justificadas |
| Investigación y diagramas | Fuentes oficiales; Consensus cuando proceda; Lucid o funciones nativas para diagramas | Otro servicio solo si aporta valor |

No asumir que un servicio disponible en ChatGPT funciona en otra IA, automatización, Worker, CI o API. Comprobar ejecución real, entorno autorizado y costes; local significa el entorno de ejecución autorizado, no necesariamente el equipo físico del usuario. Mantener el flujo cloud-only si se exige.

## 3. Créditos externos
- Firecrawl ([tarifas oficiales](https://www.firecrawl.dev/pricing)): reservar para extracción web compleja, dinámica o estructurada y fuentes que no resulten accesibles por medios suficientes gratuitos. Evitar PDF, documentos ya descargados, búsquedas que resuelve el buscador nativo, duplicados y reextracciones vigentes. Consultar saldo/ciclo y tarifa del método antes de lotes de consumo relevante; medir recibos reales. No fijar una cuota universal ni presuponer gratuidad de PDFs.
- TinyFish ([sitio oficial](https://www.tinyfish.ai/)): priorizar funciones gratuitas verificadas para búsqueda/extracción web; usar navegación dinámica e interacción solo si aporta valor y dentro de límites autorizados. Comprobar condiciones y saldo del complemento concreto: API comercial, plan, promoción y conector no tienen necesariamente las mismas cuotas. No activar agentes, monitores o flujos facturables por defecto.
- Los créditos de proveedores, tokens/cuota IA, llamadas API, minutos de cómputo y almacenamiento son independientes. Registrar si se conocen: saldo anterior/posterior, periodo, operación, consumo acreditado y coste; si no hay medición, distinguir estimación de consumo confirmado.
- Prohibido contratar, recargar, activar recargas automáticas, comprar créditos, habilitar APIs o integrar servicios que generen gastos adicionales sin autorización expresa. Los créditos incluidos también se optimizan; detener o cambiar de vía si no se puede acreditar que está dentro del presupuesto. No eludir límites ni compartir secretos.

## 4. Documentos y datos
Descargar una vez por versión, preservar original, URL oficial, fecha, referencia de página, huella o identificador cuando sea útil. Buscar variantes y normalizar texto mediante código; no dar por inexistente una coincidencia si faltan páginas, tablas o texto. OCR solo en páginas que lo requieran; verificar visualmente las dudas y conservar contexto. Reutilizar extracción validada si la versión no cambia; en vigilancia comprobar frescura, no dar por actual una copia antigua. Evitar enviar a proveedores externos documentos o datos personales sin autorización. Consultar [guía documental](opcional/markitdown.md).

## 5. Tokens y ejecución
Aplicar [eficiencia](eficiencia.md): contexto mínimo, una tarea concreta, diffs antes de recorrer repositorios, tests focalizados, reutilizar CI y resultados del mismo código y entorno si mantienen vigencia. Agrupar consultas necesarias cuando sea posible; deduplicar por identificadores/huellas; usar código determinista para tareas repetitivas e IA para ambigüedades. Cambiar de método ante fallos, no repetir intentos idénticos; respetar límites de AGENTS.md y ampliar solo por evidencia. Guardar checkpoint breve para recuperar pendientes.

## 6. Control y comunicación
No recortar fuentes, exactitud, frescura, seguridad, validación, cobertura ni controles obligatorios por ahorro. Separar fuente accesible, revisión parcial, comprobación completa, falta de publicación acreditada y fallo real. Verificar evidencia, enlaces, fechas y resultados; no inventar consumo, búsquedas, resultados o pruebas. Informar de cobertura real, herramientas utilizadas, alternativas útiles, limitaciones, costes verificables y pendientes. Para producción o automatizaciones, hacer primero piloto aislado con criterio de aceptación, coste acotado y prueba de disponibilidad en el entorno de destino; mantener el motor existente hasta validación y autorización de integración. No modificar código, dependencias, CI, despliegues ni automatizaciones por el mero hecho de consultar esta guía.
