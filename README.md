# Instrucciones-IA
Instrucciones para trabajar en proyectos economizando recursos.

Biblioteca de reglas, procedimientos y prompts reutilizables para coordinar proyectos con distintas IA. El objetivo es **maximizar la calidad con el menor consumo razonable de tokens, cuota, tiempo y cómputo**, no recortar verificaciones necesarias.

## Empezar aquí

En un proyecto que ya tiene reglas basta pedir «Aplica el AGENTS.md local» y dar la tarea. Para arrancar uno sin reglas, con acceso autorizado a GitHub:

> Consulta https://github.com/Casiusxp/Instrucciones-IA-Publica en el commit [SHA COMPLETO]. Lee únicamente AGENTS.md y el apartado del índice que corresponda a mi tarea. Aplica estas instrucciones en [REPOSITORIO/PROYECTO]. Recupera el estado actual allí; no reconstruyas el contexto desde chats anteriores. Tarea: [OBJETIVO CONCRETO]. No amplíes alcance ni generes gastos sin autorización.

La [plantilla autónoma AGENTS.md](plantillas/proyecto/AGENTS.template.md) se copia al proyecto para trabajar incluso sin acceso a esta biblioteca pública. Si hace falta un procedimiento, facilita solo ese bloque. Un enlace no concede permisos.

## Índice de consulta selectiva

| Necesidad | Abrir solo |
|---|---|
| Instrucciones permanentes y arranque | [AGENTS.md](AGENTS.md) |
| Cómo reducir consumo y recuperar contexto | [Estrategia de eficiencia](guias/eficiencia.md) |
| Estructurar el proyecto, entregar, reservar y repartir tareas entre IA | [Esquema de relevo](guias/relevo.md) |
| Reducir intervención y automatizar etapas | [Automatización](guias/opcional/automatizacion.md) |
| Desarrollo, depuración, tests, seguridad y CI | [Calidad y verificación](guias/verificacion.md) |
| Ajustes, elección de herramientas y reducir código | [Herramientas](guias/herramientas.md) |
| Revisar decisiones arquitectónicas complejas y preparar una fase gráfica | [Elephant-Goldfish, 21st.dev y Unslop](guias/opcional/arquitectura-diseno.md) |
| Consultas web, créditos externos, plugins y extracción documental | [Optimización de consultas web](guias/consultas-web.md) |
| Extraer PDF, Word, Excel y HTML para análisis por IA | [MarkItDown y Stirling PDF](guias/opcional/markitdown.md) |
| Crear proyecto, continuar o cambiar de IA; tareas generales, documentos o recurrentes | [Prompts generales](prompts/general.md) |
| Implementar, corregir, auditar, reauditar | [Prompts de ingeniería](prompts/ingenieria.md) |
| Validar, integrar, desplegar, cerrar o resolver conflictos | [Prompts de entrega](prompts/entrega.md) |
| Skills manuales de Claude Code | [Plantilla Claude](plantillas/claude-skills/README.md) |
| Instalar instrucciones en Copilot o Claude Code | [Copilot](plantillas/adaptadores/copilot-instructions.md) · [CLAUDE.md](plantillas/adaptadores/CLAUDE.template.md) |
| Instrucciones de un proyecto nuevo | [AGENTS.md de proyecto](plantillas/proyecto/AGENTS.template.md) |
| Estado y siguiente tarea | [PROJECT_STATE.md](plantillas/proyecto/PROJECT_STATE.md) |
| Hoja de ruta por fases y diagrama versionado | [ROADMAP.md](plantillas/proyecto/ROADMAP.md) |
| Mapa de archivos y puntos de entrada | [PROJECT_MAP.md](plantillas/proyecto/PROJECT_MAP.md) |
| Cola de tareas y decisiones | [TODO.md](plantillas/proyecto/TODO.md) · [DECISIONS.md](plantillas/proyecto/DECISIONS.md) |

## Cómo integrarlo en cada proyecto

Las rutas antiguas de `plantillas/` son copias completas de las de `proyecto/` y `adaptadores/`, sincronizadas por el comprobador; las guías y prompts movidos dejan una redirección.

1. Copia/adapta las plantillas necesarias. AGENTS.md es la fuente canónica; las copias indican el commit de origen. Actualiza primero la fuente y sincroniza las copias cuando proceda, preservando reglas específicas.
2. Mantén estado, mapa, criterios y decisiones en el proyecto. El cargador anterior solo es necesario si el proyecto aún no tiene instrucciones locales.
3. Incorpora técnicas nuevas cuando demuestren utilidad; no incluyas datos confidenciales ni historial de proyectos.

## Antes de publicar cambios en la biblioteca

Comprueba enlaces internos, sincronización de la plantilla y del checkpoint, que las rutas antiguas sigan existiendo, las redirecciones, las anclas antiguas y el tamaño de las reglas permanentes y de cada fila del índice. Los tokens son una estimación (caracteres/4), no una medición; la fase 5 (medir cuota, tiempo y errores en tareas reales) está pendiente. Requiere Python 3.9 o posterior, sin dependencias ni red:

```bash
python3 scripts/comprobar.py
```

Si cambias el script, ejecuta también `python3 -B -m unittest discover -s scripts`. No hay CI: la comprobación es manual.

## Versión inicial

Edición pública inicial. Los ejemplos y datos concretos son ficticios; las prácticas se basan en experiencia generalizada. Verifica comandos, modelos y límites vigentes. Ningún prompt garantiza ahorro fijo ni evita límites de proveedor.
