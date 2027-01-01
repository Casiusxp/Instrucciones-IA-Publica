# Efficient AI Workflows

![EAIW — Efficient AI Workflows: purposeful coordination, verified delivery](assets/eaiw-banner.svg)

[English](#efficient-ai-workflows) · [Español](#instrucciones-ia)

**Make AI-assisted projects more efficient without compromising quality or safety.** A reusable library of instructions, procedures, prompts and templates for coordinating coding agents and other AI assistants across projects. The goal is to maximize quality while minimizing unnecessary token, quota, time and compute consumption—not to skip essential verification.

Works as a provider-neutral playbook for tools such as Claude Code, Codex and GitHub Copilot. Operational instructions, prompts, templates and skills are written in English only. Explanatory documentation is available in English and Spanish; use the relevant language rather than reading both. Protocol keys and legacy paths remain stable.

## Start here

If your project already has instructions, ask your agent to apply its local AGENTS.md and give it a focused task. For a project without rules, with authorized GitHub access:

> Read https://github.com/Casiusxp/efficient-ai-workflows at commit [FULL SHA]. Read only AGENTS.md and the index section relevant to this task. Apply these instructions in [REPOSITORY/PROJECT]. Recover the current state from the project rather than reconstructing context from previous chats. Task: [SPECIFIC GOAL]. Do not extend the scope or incur costs without authorization.

Copy the [self-contained AGENTS.md template](plantillas/proyecto/AGENTS.template.md) into a project so it can work without access to this library. When a procedure is needed, provide only the relevant section. A link does not grant permissions.

**New here?** Read the [five-minute fictional walkthrough](docs/en/quickstart-example.md) or start with the English [essential rules](AGENTS.md), [efficiency guide](docs/en/efficiency.md) and [handoff procedure](docs/en/handoff.md). AGENTS.md is the canonical English instruction file.

## The workflow

![Five stages: Plan, Implement, Audit, Validate, Handoff](assets/eaiw-workflow.svg)

**Plan → Implement → Audit → Validate → Handoff.** Use the relevant stage only; independent audit, verified evidence and the owner's authorization remain separate requirements. No workflow step grants permission to merge, publish, spend or trigger CI.

[Complete language index](docs/LANGUAGES.md) · [Spanish index](#índice-de-consulta-selectiva)

## What is included

### Start and resume

| Need | Read only |
|---|---|
| Core operating rules and project start | [AGENTS.md](AGENTS.md) |
| Reduce token waste and recover context | [Efficiency strategy](docs/en/efficiency.md) |
| Start, resume or switch AI assistants; general tasks | [General prompts](prompts/general.md) |
| Initial project setup and AI coordination | [Setup guide](docs/project-setup.md) |
| Important unresolved technical decisions | [Lightweight decision council](docs/decision-council.md) |
| Manual Claude Code skills | [Claude skills template](plantillas/claude-skills/README.md) |
| Configure Copilot or Claude Code | [Copilot](plantillas/adaptadores/copilot-instructions.md) · [CLAUDE.md](plantillas/adaptadores/CLAUDE.template.md) |
| New project instructions | [Project AGENTS.md](plantillas/proyecto/AGENTS.template.md) |
| Current state and next task | [PROJECT_STATE.md](plantillas/proyecto/PROJECT_STATE.md) |
| File map and entry points | [PROJECT_MAP.md](plantillas/proyecto/PROJECT_MAP.md) |

### Plan and coordinate

| Need | Read only |
|---|---|
| Structure projects, handoffs and AI coordination | [Handoff procedure](docs/en/handoff.md) |
| Reduce manual intervention and automate stages | [Automation](docs/en/guias/opcional/automatizacion.md) |
| Phased roadmap and versioned diagram | [ROADMAP.md](plantillas/proyecto/ROADMAP.md) |
| Daily roadmap and GitHub Projects review | [roadmap-diario skill](plantillas/claude-skills/.claude/skills/roadmap-diario/SKILL.md) |
| Task queue and decisions | [TODO.md](plantillas/proyecto/TODO.md) · [DECISIONS.md](plantillas/proyecto/DECISIONS.md) |

### Build, audit and deliver

| Need | Read only |
|---|---|
| Optional evidence-led development | [Focused workflow](docs/evidence-led-development.md) |
| Development, debugging, tests, security and CI | [Quality and verification](docs/en/guias/verificacion.md) |
| Implement, fix, audit and re-audit | [Engineering prompts](prompts/ingenieria.md) |
| Validate, integrate, deploy and resolve conflicts | [Delivery prompts](prompts/entrega.md) |

### Choose specialist tools

| Need | Read only |
|---|---|
| Tool selection and code reduction | [Tools](docs/en/guias/herramientas.md) |
| Architectural decisions and visual design | [Architecture and design](docs/en/guias/opcional/arquitectura-diseno.md) |
| Android or hybrid app UI | [Android design: Frontend Design, Android Skills and Stitch](docs/en/guias/opcional/diseno-android.md) |
| Technical illustration and visual verification | [Blender + AI finish](docs/en/guias/opcional/ilustracion-tecnica.md) |
| Photo editing, preserve people | [Background-only editing](docs/en/guias/opcional/edicion-fotografica.md) |
| Web research, external credits and document extraction | [Web search optimization](docs/en/guias/consultas-web.md) |
| Extract PDF, Word, Excel and HTML | [MarkItDown and Stirling PDF](docs/en/guias/opcional/markitdown.md) |

## Use it in your project

Older template paths remain full copies of the templates in the project and adapter directories, synchronized by the checker. Moved guides and prompts retain redirects.

1. Copy and adapt the templates you need. AGENTS.md is the canonical source; record the source commit when copying. Update the source first and synchronize copies as appropriate while preserving project-specific rules.
2. Keep project state, file maps, acceptance criteria and decisions in the project. The introductory prompt is only needed when the project does not have local instructions.
3. Adopt new techniques only when their value is demonstrated. Do not include confidential data or private project history.

## Verify changes

Check internal links, template and checkpoint synchronization, legacy paths and anchors, and the size of permanent rules and each index row. Token figures are estimates (characters divided by four), not measurements; measuring real quota, time and error rates remains pending.

Python 3.9 or later, no additional dependencies or network required:

```bash
python3 scripts/comprobar.py
```

If changing the checker, also run `python3 -B -m unittest discover -s scripts`. There is no CI; these checks run manually.

## Scope and limitations

Initial public edition. Specific examples and data are fictional; practices are based on generalized experience. Verify current commands, models and limits. No prompt guarantees a fixed token saving or overrides provider limits.

---

# Instrucciones-IA
Instrucciones para trabajar en proyectos economizando recursos.

Biblioteca de reglas, procedimientos y prompts reutilizables para coordinar proyectos con distintas IA. El objetivo es **maximizar la calidad con el menor consumo razonable de tokens, cuota, tiempo y cómputo**, no recortar verificaciones necesarias.

## Empezar aquí

En un proyecto que ya tiene reglas basta pedir «Aplica el AGENTS.md local» y dar la tarea. Para arrancar uno sin reglas, con acceso autorizado a GitHub:

Utiliza el [prompt de arranque en inglés](#start-here). Las instrucciones operativas se mantienen únicamente en inglés para evitar duplicar contexto; las guías explicativas están en ambos idiomas.

La [plantilla autónoma AGENTS.md](plantillas/proyecto/AGENTS.template.md) se copia al proyecto para trabajar incluso sin acceso a esta biblioteca pública. Si hace falta un procedimiento, facilita solo ese bloque. Un enlace no concede permisos.

**¿Es tu primera vez?** Sigue el [ejemplo ficticio de cinco minutos](docs/quickstart-example.md) para ver cómo se coordinan dos IA sin duplicar trabajo. Las [guías esenciales en inglés](docs/en/AGENTS.md) complementan las fuentes canónicas en español.

## Flujo de trabajo

**Planificar → Implementar → Auditar → Validar → Relevar.** Usa solo la etapa pertinente. Auditoría independiente, evidencia verificada y autorización del propietario son requisitos distintos; ninguna etapa permite fusionar, publicar, gastar o activar CI por sí sola. [Diagrama del flujo](#the-workflow).

[Índice completo de idiomas](docs/LANGUAGES.md) · [Índice en inglés](#what-is-included)

## Índice de consulta selectiva

### Arrancar y retomar

| Necesidad | Abrir solo |
|---|---|
| Instrucciones permanentes y arranque | [AGENTS.md](AGENTS.md) |
| Cómo reducir consumo y recuperar contexto | [Estrategia de eficiencia](guias/eficiencia.md) |
| Crear proyecto, continuar o cambiar de IA; tareas generales, documentos o recurrentes | [Prompts generales](prompts/general.md) |
| Configuración inicial y coordinación entre IA | [Guía de configuración](docs/project-setup.md#configuración-del-proyecto-y-coordinación-segura) |
| Decisiones técnicas importantes sin resolver | [Consejo de decisión ligero](docs/decision-council.md#consejo-de-decisión-ligero) |
| Skills manuales de Claude Code | [Plantilla Claude](plantillas/claude-skills/README.md) |
| Instalar instrucciones en Copilot o Claude Code | [Copilot](plantillas/adaptadores/copilot-instructions.md) · [CLAUDE.md](plantillas/adaptadores/CLAUDE.template.md) |
| Instrucciones de un proyecto nuevo | [AGENTS.md de proyecto](plantillas/proyecto/AGENTS.template.md) |
| Estado y siguiente tarea | [PROJECT_STATE.md](plantillas/proyecto/PROJECT_STATE.md) |
| Mapa de archivos y puntos de entrada | [PROJECT_MAP.md](plantillas/proyecto/PROJECT_MAP.md) |

### Planificar y coordinar

| Necesidad | Abrir solo |
|---|---|
| Estructurar el proyecto, entregar, reservar y repartir tareas entre IA | [Esquema de relevo](guias/relevo.md) |
| Reducir intervención y automatizar etapas | [Automatización](guias/opcional/automatizacion.md) |
| Hoja de ruta por fases y diagrama versionado | [ROADMAP.md](plantillas/proyecto/ROADMAP.md) |
| Revisión diaria conjunta roadmap y GitHub Projects | [Skill roadmap-diario](plantillas/claude-skills/.claude/skills/roadmap-diario/SKILL.md) |
| Cola de tareas y decisiones | [TODO.md](plantillas/proyecto/TODO.md) · [DECISIONS.md](plantillas/proyecto/DECISIONS.md) |

### Desarrollar, auditar y entregar

| Necesidad | Abrir solo |
|---|---|
| Desarrollo basado en evidencia (opcional) | [Flujo focalizado](docs/evidence-led-development.md#desarrollo-focalizado-basado-en-evidencia) |
| Desarrollo, depuración, tests, seguridad y CI | [Calidad y verificación](guias/verificacion.md) |
| Implementar, corregir, auditar, reauditar | [Prompts de ingeniería](prompts/ingenieria.md) |
| Validar, integrar, desplegar, cerrar o resolver conflictos | [Prompts de entrega](prompts/entrega.md) |

### Elegir herramientas específicas

| Necesidad | Abrir solo |
|---|---|
| Ajustes, elección de herramientas y reducir código | [Herramientas](guias/herramientas.md) |
| Revisar decisiones arquitectónicas complejas y preparar una fase gráfica | [Elephant-Goldfish, 21st.dev y Unslop](guias/opcional/arquitectura-diseno.md) |
| Diseñar o revisar una interfaz Android | [Diseño Android: Frontend Design, Android Skills y Stitch](guias/opcional/diseno-android.md) |
| Ilustración técnica y auditoría visual | [Blender + acabado con IA](guias/opcional/ilustracion-tecnica.md) |
| Edición fotográfica sin alterar personas | [Máscara y cambio de fondo](guias/opcional/edicion-fotografica.md) |
| Consultas web, créditos externos, plugins y extracción documental | [Optimización de consultas web](guias/consultas-web.md) |
| Extraer PDF, Word, Excel y HTML para análisis por IA | [MarkItDown y Stirling PDF](guias/opcional/markitdown.md) |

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
