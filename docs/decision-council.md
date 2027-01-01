# Lightweight decision council

[Español](#consejo-de-decisión-ligero)

The [manual skill](../plantillas/claude-skills/.claude/skills/decision-council/SKILL.md) helps resolve difficult architecture, design or security tradeoffs when explicitly requested. It is an original, bounded workflow inspired by the general council concept, not a copy or installation of an external implementation. It needs no new service, OpenRouter API, purchase or schedule. Use it only when available evidence does not settle the question.

Three separate agents receive the same neutral brief and give opinions (up to 150 words each); one independent reviewer compares anonymized A/B/C opinions (up to 170 words); the coordinator synthesizes the recommendation, disagreement, evidence gaps and next step. Five interventions versus eleven in a larger council pattern is a count of contributions, not measured token or cost savings. If separated agents are unavailable, simulated views must be disclosed as such or the coordinator answers normally.

A completed pilot used three separate opinions, one anonymized cross-review and one synthesis in 76 seconds. It surfaced delayed synchronization, revocation, acceptance criteria and timing issues; tokens were not measured. This is a limited process result, not proof of decision accuracy or general runtime.

Example (fictional): a private activity challenge might accept automatically sourced steps while keeping manual activities personal. The council compares delayed-sync treatment, removal on revocation and synthetic acceptance tests. It recommends a limited trial, identifies what requires provider-policy verification and leaves implementation unapproved. The example does not identify a real project or certify the measurement source.

No external tools are invoked by the council, no confidential context or unsanitized transcripts are shared, and there are no automatic changes. Consensus is not evidence or a substitute for independent code audit. The recommendation has no authority to implement, merge, spend or publish.

Reference for the general multi-opinion council concept: [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council). No external code or text is incorporated; no dependency or license is inferred.

---

# Consejo de decisión ligero

La [skill manual](../plantillas/claude-skills/.claude/skills/decision-council/SKILL.md) ayuda a resolver decisiones difíciles de arquitectura, diseño o seguridad cuando se solicita expresamente. Es un flujo original y acotado inspirado en el concepto general de consejo, no una copia o instalación de una implementación externa. No necesita servicios nuevos, API OpenRouter, compras ni programación. Se usa solo cuando la evidencia disponible no resuelve la cuestión.

Tres agentes separados reciben la misma pregunta neutral y emiten opiniones (máximo 150 palabras cada una); un revisor independiente compara opiniones anonimizadas A/B/C (máximo 170 palabras); el coordinador sintetiza recomendación, desacuerdos, vacíos de evidencia y siguiente paso. Cinco intervenciones frente a once de un patrón de consejo más amplio es un recuento de aportaciones, no una medición de tokens o ahorro. Si no existen agentes separados, las perspectivas simuladas se identifican como tales o se responde normalmente.

Un piloto completado usó tres opiniones separadas, una revisión cruzada anónima y una síntesis en 76 segundos. Identificó sincronización tardía, revocación, criterios de aceptación y problemas temporales; no se midieron tokens. Es un resultado acotado de proceso, no prueba de precisión de decisiones ni de duración general.

Ejemplo ficticio: un reto privado de actividad puede admitir pasos de origen automático y mantener las actividades manuales en el historial personal. El consejo compara sincronización tardía, retirada por revocación y pruebas de aceptación sintéticas. Recomienda una prueba limitada, señala qué políticas del proveedor deben verificarse y deja la implementación sin aprobar. El ejemplo no identifica un proyecto real ni certifica la fuente de medición.

El consejo no invoca herramientas externas, no comparte contexto confidencial ni transcripciones sin sanear y no realiza cambios automáticos. Consenso no equivale a evidencia ni sustituye una auditoría independiente del código. La recomendación no autoriza implementar, fusionar, gastar ni publicar.

Referencia al concepto general de consejo multivista: [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council). No se incorpora código ni texto externo, ni se presupone dependencia o licencia.
