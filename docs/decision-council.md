# Lightweight decision council

[Español](#consejo-de-decisión-ligero)

The [manual skill](../plantillas/claude-skills/.claude/skills/decision-council/SKILL.md) is a required checkpoint before presenting consequential unresolved technical decisions or material blockers to the owner, not a routine approval ritual. It is an original, bounded workflow inspired by the general council concept, not a copy or installation of an external implementation. It needs no new service, OpenRouter API, purchase or schedule. The coordinator manually invokes it when needed in current and future projects using these rules. Skip trivial choices, questions already settled by verified evidence and unchanged decisions with a valid prior council; this is not a new automatic trigger.

Four separate agents receive the same neutral brief and give opinions (up to 150 words each): three decision-specific roles and a mandatory tool and evidence specialist. One independent reviewer compares anonymized A/B/C/D opinions (up to 170 words); the coordinator synthesizes recommendations, disagreements, evidence gaps and next step. At most six interventions; no token or cost savings are inferred. If any separated role is unavailable, disclose the gap or explicitly label simulated perspectives; do not claim independent advice. Keep a decision pending if independence is necessary, while continuing unrelated authorized work.

Earlier three-opinion pilot: cross-review and synthesis in 76 seconds; surfaced delayed sync, revocation, acceptance criteria and timing. Tokens unmeasured; no general accuracy/runtime claim.

Example (fictional): a private activity challenge might accept automatically sourced steps while keeping manual activities personal. The council compares delayed-sync treatment, removal on revocation and synthetic acceptance tests. It recommends a limited trial, identifies what requires provider-policy verification and leaves implementation unapproved. The example does not identify a real project or certify the measurement source.

**Mandatory tool selection and use.** The specialist consults the relevant EAIW catalogue ([selected tools](en/guias/herramientas.md#selected-tools), [pilot records](en/docs/archivo/herramientas-pilotos.md)); the coordinator or advisers actually use relevant, available and safe tools for authorized read-only checks, without repeating evidence collection. Record a short inventory: purpose, availability, compatibility, permissions, privacy/security, verified quota/cost, source and results; justify material exclusions or unavailability and disclose unknowns. Prefer existing native/local tools and official sources. Never invoke every plugin, disclose credentials or confidential context, share unsanitized transcripts, or incur cost, install, integrate or transfer data without the required authorization. Catalogue listings do not grant permission. The specialist advises independently and does not implement decisions or replace the independent auditor. No automatic changes. Consensus is not evidence or a substitute for independent code audit. The recommendation itself has no authority to implement, merge, spend or publish.

## From blocker to next authorized action

The coordinator identifies a material unresolved technical choice, obtains four separate opinions (including tools/cost), requests one independent anonymized cross-review, and synthesizes one bounded recommendation. Only then, outside the council, continue eligible work already authorized or ask the owner for the outstanding decision. Follow [P25](../prompts/entrega.md#p25-integrar-una-pr-autorizada) and the existing [authorization policy](../guias/relevo.md). The council review is not the independent audit of an implementation; all exact-revision, validation, cost and rollback gates remain, as do required platform confirmations. The owner approves new authorization, not the council.

| Fictional case | Council and action |
| --- | --- |
| Simple known correction within scope | No council; complete only the authorized work with applicable checks. |
| Important unresolved design or security tradeoff / material blocker | Council before owner question; recommend next step, uncertainty and required approval. |
| Authorized green or equivalent yellow class with unchanged scope/risk | If a new consequential choice remains, hold council; otherwise reuse verified evidence. Continue only when existing approval and all required gates pass; no redundant owner question. |
| First or changed yellow class | Council when technical choice is consequential and unresolved; specific first/new class approval before the restricted action, regardless of verdict. |
| Red action (e.g. authentication, sensitive data, public exposure, deploy or spend) | Council if unresolved technical decision; specific approval always, with no spending or state changes inferred from the recommendation. |
| Urgent incident or missing independent adviser | Stop unsafe activity, preserve evidence and notify promptly; do not delay necessary containment/confirmation. Disclose missing roles; no invented independence. Keep unresolved affected work pending, not independent authorized tasks. |

A previously approved class does not cover an expanded risk or scope. A technical recommendation does not remove a required consent. The policy does not grant default permission, add background execution, or make the council a gate for routine minor work.

Reference for the general multi-opinion council concept: [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council). No external code or text is incorporated; no dependency or license is inferred.

---

# Consejo de decisión ligero

La [skill manual](../plantillas/claude-skills/.claude/skills/decision-council/SKILL.md) es un paso obligatorio antes de presentar al propietario decisiones técnicas importantes sin resolver o bloqueos materiales, no un trámite para aprobaciones rutinarias. Es un flujo original y acotado inspirado en el concepto general de consejo, no una copia o instalación de una implementación externa. No necesita servicios nuevos, API OpenRouter, compras ni programación. El coordinador la activa manualmente cuando proceda en proyectos actuales y futuros que adopten estas reglas. Omite las decisiones triviales, las cuestiones resueltas mediante evidencia verificada y decisiones sin cambios con consejo previo válido; no es un disparador automático nuevo.

Cuatro agentes separados reciben la misma pregunta neutral y emiten opiniones (máximo 150 palabras cada una): tres roles adaptados a la decisión y un especialista obligatorio en herramientas y evidencia. Un revisor independiente compara opiniones anonimizadas A/B/C/D (máximo 170 palabras); el coordinador sintetiza recomendación, desacuerdos, vacíos de evidencia y siguiente paso. Máximo seis intervenciones, sin inferir ahorro de tokens o coste. Si falta algún rol separado, declara la carencia o marca expresamente las perspectivas simuladas; no afirmes independencia. Deja pendiente la decisión si es necesaria esa independencia, sin detener otros trabajos autorizados.

Piloto anterior de tres opiniones: revisión cruzada y síntesis en 76 segundos; detectó sincronización tardía, revocación, criterios de aceptación y tiempos. Tokens sin medir; no demuestra precisión ni duración general.

Ejemplo ficticio: un reto privado de actividad puede admitir pasos de origen automático y mantener las actividades manuales en el historial personal. El consejo compara sincronización tardía, retirada por revocación y pruebas de aceptación sintéticas. Recomienda una prueba limitada, señala qué políticas del proveedor deben verificarse y deja la implementación sin aprobar. El ejemplo no identifica un proyecto real ni certifica la fuente de medición.

**Selección y uso obligatorio de herramientas.** El especialista consulta el catálogo EAIW pertinente ([herramientas seleccionadas](../guias/herramientas.md#herramientas-seleccionadas), [pilotos](archivo/herramientas-pilotos.md)); el coordinador o los asesores usan efectivamente herramientas pertinentes, disponibles y seguras para comprobaciones autorizadas de solo lectura, sin duplicar la obtención de evidencia. Registra un inventario breve: finalidad, disponibilidad, compatibilidad, permisos, privacidad/seguridad, cuota/coste verificados, fuente y resultados; justifica exclusiones relevantes o indisponibilidad y declara incógnitas. Prioriza herramientas nativas/locales disponibles y fuentes oficiales. No invoques todos los plugins, expongas credenciales o contexto confidencial, compartas transcripciones sin sanear ni gastes, instales, integres o transfieras datos sin la autorización exigida. El catálogo no concede permisos. El especialista asesora de forma independiente, no implementa decisiones ni sustituye al auditor independiente. No hay cambios automáticos. Consenso no equivale a evidencia ni sustituye una auditoría independiente del código. La recomendación por sí sola no autoriza implementar, fusionar, gastar ni publicar.

## Del bloqueo a la siguiente actuación autorizada

El coordinador identifica una decisión técnica material sin resolver, obtiene cuatro opiniones separadas (incluidas herramientas y coste), solicita una revisión cruzada independiente anonimizada y sintetiza una recomendación acotada. Solo después, fuera del consejo, continúa el trabajo elegible ya autorizado o consulta al propietario por la decisión pendiente. Sigue [P25](../prompts/entrega.md#p25-integrar-una-pr-autorizada) y la [política de autorización](../guias/relevo.md) vigente. La revisión del consejo no es la auditoría independiente de una implementación; se mantienen todos los controles de revisión exacta, validación, coste y reversión, y las confirmaciones de plataforma exigidas. El propietario concede la autorización nueva, no el consejo.

| Caso ficticio | Consejo y actuación |
| --- | --- |
| Corrección sencilla conocida dentro del alcance | Sin consejo; completar solo el trabajo autorizado con las comprobaciones aplicables. |
| Alternativa importante de diseño/seguridad sin resolver o bloqueo material | Consejo antes de consultar al propietario; recomendar siguiente paso, incertidumbre y aprobación necesaria. |
| Verde autorizado o clase amarilla equivalente sin cambios de alcance/riesgo | Si queda una decisión nueva importante, consejo; en otro caso reutilizar evidencia verificada. Continuar solo con autorización vigente y todos los controles exigidos; sin consulta redundante. |
| Primera clase amarilla o clase modificada | Consejo si la decisión técnica es importante y no está resuelta; aprobación específica primera/nueva antes de la acción restringida, con independencia del dictamen. |
| Acción roja (p. ej., autenticación, datos sensibles, exposición pública, despliegue o gasto) | Consejo si queda una decisión técnica sin resolver; aprobación específica siempre, sin inferir gasto ni cambios de estado de la recomendación. |
| Incidente urgente o asesor independiente no disponible | Detener la actividad insegura, conservar evidencia y avisar sin demora; no retrasar contención o confirmaciones necesarias. Declarar carencias sin inventar independencia. Dejar pendiente el trabajo afectado sin bloquear tareas independientes autorizadas. |

Una clase autorizada no cubre ampliaciones de riesgo o alcance. Una recomendación técnica no elimina el consentimiento requerido. La política no concede permisos por defecto, no añade ejecución en segundo plano ni convierte el consejo en un control de cambios menores rutinarios.

Referencia al concepto general de consejo multivista: [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council). No se incorpora código ni texto externo, ni se presupone dependencia o licencia.
