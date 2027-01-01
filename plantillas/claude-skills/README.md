# Manual skills for Claude Code

[Español](#skills-manuales-para-claude-code)

Seven short procedures with manual activation: `/retomar`, `/validar`, `/auditar`, `/relevo`, `/roadmap-diario`, `/setup-project` and `/decision-council`.

## Installation in the project
Copy the [.claude/skills](.claude/skills) directory to the target repository's root without overwriting customizations. Keep `AGENTS.md` and `PROJECT_STATE.md` as references; do not create another status file. Work on a branch and verify CI triggers before publishing changes. Open a new Claude Code session in the remote environment and check that it recognizes all seven commands. No build or Actions run is necessary to verify recognition.

| Command | Purpose |
|---|---|
| `/retomar` | Recover status from GitHub without editing |
| `/validar` | Reuse CI and check necessary regressions |
| `/auditar` | Audit a SHA without editing: severity-ranked findings and verdict |
| `/relevo` | Handoff in issue/PR; if none, six-item checkpoint with previous checkpoint archived |
| `/decision-council` | Four independent opinions including a tool/evidence specialist, and one anonymous review; required before important unresolved technical decisions, advisory only |
| `/setup-project` | Initialize/resume coordination; confirm missing settings, no side effects until approval |
| `/roadmap-diario` | Coordinated daily review of roadmap and GitHub Projects board, with evidence and deduplication |

All seven have `disable-model-invocation: true`. Do not install simultaneously account-level or personal versions with identical names if strictly manual activation must be retained. The rules grant no permissions and guarantee no particular savings. See [official Claude Code documentation](https://code.claude.com/docs/en/skills).

The roadmap skill is portable as Markdown: if another agent supports Agent Skills, install just its folder at the documented compatible path (e.g. `.agents/skills/` for some clients) after approval; otherwise apply the guide directly when resuming. Do not depend on a ChatGPT task or treat the skill as a scheduler. Do not copy two identically named versions at once. Check actual activation and compatibility before use.

## Source
Adapted from this library's general procedures and practical experience. The `relevo` skill creates the history even without a previous checkpoint. Keep the general template here and selectively synchronize future adaptations without duplicating project documentation.

---

# Skills manuales para Claude Code

Siete procedimientos breves, con activación manual: `/retomar`, `/validar`, `/auditar`, `/relevo`, `/roadmap-diario`, `/setup-project` y `/decision-council`.

## Instalación en el proyecto
Copia el directorio [.claude/skills](.claude/skills) a la raíz del repositorio destino, sin sobrescribir personalizaciones. Conserva `AGENTS.md` y `PROJECT_STATE.md` como referencias; no crees otro estado. Trabaja en una rama y verifica los disparadores de CI antes de publicar cambios. Abre una sesión nueva de Claude Code en el entorno remoto y comprueba que reconoce los siete comandos. No es preciso compilar ni ejecutar Actions para verificar el reconocimiento.

| Comando | Propósito |
|---|---|
| `/retomar` | Recuperar estado desde GitHub, sin editar |
| `/validar` | Reutilizar CI y comprobar regresiones necesarias |
| `/auditar` | Revisar un SHA sin editar: hallazgos por severidad y dictamen |
| `/relevo` | Relevo en la issue/PR; sin ella, checkpoint de seis puntos con el anterior archivado |
| `/decision-council` | Cuatro opiniones independientes (especialista en herramientas/evidencia incluido) y revisión anónima; obligatorio antes de decisiones técnicas importantes sin resolver, solo asesoramiento |
| `/setup-project` | Configuración/reanudación de coordinación; sin efectos hasta aprobar |
| `/roadmap-diario` | Revisión coordinada diaria del roadmap y tablero GitHub Projects, con evidencia y deduplicación |

Las siete tienen `disable-model-invocation: true`. No instales simultáneamente versiones homónimas de cuenta o personales si necesitas conservar la activación estrictamente manual. Las reglas no conceden permisos ni garantizan un ahorro concreto. Consulta la [documentación oficial de Claude Code](https://code.claude.com/docs/en/skills).

La nueva skill de roadmap es portable como Markdown: si el otro agente admite Agent Skills, instalar solo su carpeta en la ruta compatible documentada (p. ej. `.agents/skills/` en algunos clientes), previa autorización; si no, aplicar la guía directamente al retomar. No depender de una tarea ChatGPT ni considerar la skill un scheduler. No copiar a la vez dos versiones homónimas. Verificar activación y compatibilidad real antes de usarla.

## Procedencia
Adaptadas de los procedimientos generales de esta biblioteca y de experiencia práctica. La skill `relevo` crea el historial aunque no haya checkpoint previo. Mantén aquí la plantilla general y sincroniza futuras adaptaciones de forma selectiva, sin duplicar la documentación del proyecto.
