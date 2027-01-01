# Skills manuales para Claude Code

Cinco procedimientos breves, con activación manual: `/retomar`, `/validar`, `/auditar`, `/relevo` y `/roadmap-diario`.

## Instalación en el proyecto
Copia el directorio [.claude/skills](.claude/skills) a la raíz del repositorio destino, sin sobrescribir personalizaciones. Conserva `AGENTS.md` y `PROJECT_STATE.md` como referencias; no crees otro estado. Trabaja en una rama y verifica los disparadores de CI antes de publicar cambios. Abre una sesión nueva de Claude Code en el entorno remoto y comprueba que reconoce los cinco comandos. No es preciso compilar ni ejecutar Actions para verificar el reconocimiento.

| Comando | Propósito |
|---|---|
| `/retomar` | Recuperar estado desde GitHub, sin editar |
| `/validar` | Reutilizar CI y comprobar regresiones necesarias |
| `/auditar` | Revisar un SHA sin editar: hallazgos por severidad y dictamen |
| `/relevo` | Relevo en la issue/PR; sin ella, checkpoint de seis puntos con el anterior archivado |
| `/roadmap-diario` | Revisión coordinada diaria del roadmap y tablero GitHub Projects, con evidencia y deduplicación |

Las cinco tienen `disable-model-invocation: true`. No instales simultáneamente versiones homónimas de cuenta o personales si necesitas conservar la activación estrictamente manual. Las reglas no conceden permisos ni garantizan un ahorro concreto. Consulta la [documentación oficial de Claude Code](https://code.claude.com/docs/en/skills).

La nueva skill de roadmap es portable como Markdown: si el otro agente admite Agent Skills, instalar solo su carpeta en la ruta compatible documentada (p. ej. `.agents/skills/` en algunos clientes), previa autorización; si no, aplicar la guía directamente al retomar. No depender de una tarea ChatGPT ni considerar la skill un scheduler. No copiar a la vez dos versiones homónimas. Verificar activación y compatibilidad real antes de usarla.

## Procedencia
Adaptadas de los procedimientos generales de esta biblioteca y de experiencia práctica. La skill `relevo` crea el historial aunque no haya checkpoint previo. Mantén aquí la plantilla general y sincroniza futuras adaptaciones de forma selectiva, sin duplicar la documentación del proyecto.
