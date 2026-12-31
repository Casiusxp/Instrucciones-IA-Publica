# Roadmap · [PROYECTO] v[VERSIÓN]

**Objetivo aprobado:** [resultado final y público destinatario]. Fecha de decisión: [fecha]. Fuente: [issue meta/requisitos]. Límites: [datos, entornos, coste, accesibilidad, plataforma y publicación]. No convertir las estimaciones en compromisos.

![Diagrama del roadmap](ROADMAP.png)

Vincular al diagrama editable si existe. Exportar a imagen y versionarla en la misma rama que esta página; no depender de enlaces externos para recuperar el plan. Si aún no hay imagen, sustituir el marcador por «diagrama pendiente».

| Fase | Estado | Puerta de salida verificable | Dependencias | Responsable / evidencia |
|---|---|---|---|---|
| 0. Base | [estado] | [hechos y comprobaciones] | — | [enlace] |
| 1. Estabilidad | [estado] | [pruebas y aceptación] | 0 | [rol / issue] |
| 2. Diseño de entrega | [estado] | [arquitectura, requisitos, seguridad, coste aprobados] | 1 | [rol / issue] |
| 3. Construcción y QA | [estado] | [validación en entorno aislado, datos ficticios] | 2 | [rol / issue] |
| 4. Beta/aceptación | [estado] | [criterios, normativa/políticas y evidencias reales] | 3 | [rol / issue] |
| 5. Publicación | [estado] | [aprobación explícita, validación post-entrega] | 4 | [rol / issue] |

Adaptar etapas a cada proyecto. Fechas y porcentajes solo si medidos o expresamente etiquetados como estimaciones. Separar lo implementado de lo validado y de lo publicado; no confundir versión de código con versión desplegada. Identificar decisiones pendientes y funcionalidades aplazadas. Revisión diaria única mientras el proyecto esté activo (corte: [fecha/hora], base: [SHA/enlace]). Contrastar cambios reales acumulados; actualizar documento y diagrama juntos solo si cambiaron hitos, decisiones, bloqueos o próximos pasos. Si nada cambió, no editar. Enlazar desde PROJECT_STATE.md; respetar reservas y no fusionar, activar CI, publicar ni gastar por el mero mantenimiento del roadmap; nunca usar un roadmap como autorización para actuar fuera de alcance.

## Coordinación
[Relevo entre IA](https://github.com/Casiusxp/Instrucciones-IA-Publica/blob/main/guias/relevo.md): roles, reserva y entrega. Registrar cada cambio real de etapa en la issue/PR. No gastar, fusionar ni desplegar sin aprobación expresa.
