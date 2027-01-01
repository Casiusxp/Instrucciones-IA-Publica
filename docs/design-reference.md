# DESIGN.md reference workflow / Flujo de referencias de diseño

[Español](#español)

[Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) is an optional collection of design-analysis documents. It can help identify which kinds of typography, spacing, layout and interaction decisions belong in a design contract. It is not a requirement, installation, service connection or automatic redesign.

Reviewed upstream revision [990a5dc](https://github.com/VoltAgent/awesome-design-md/tree/990a5dcc995de6690a4af28ad65c2cad0b2eb475). The repository root has an MIT license, but individual analyses can declare a different license (for example the Basecamp and Algolia entries label themselves DESIGN.md Pro, cite a getdesign.md license, and require attribution). The root license is not proof of rights to individual analyses, brands, fonts or assets. This library includes no copied analyses, tokens or branded assets and does not use Pro, a paid plan, APIs or subscriptions. Check the current file-specific terms before any reuse; skip uncertain material.

The original [portable DESIGN.md template](../plantillas/proyecto/DESIGN.template.md) documents requirements, identity, tokens, responsive layout, components, accessible interaction and evidence. An existing approved design remains authoritative. Frontend Design can complement visual review, Android Skills can supplement platform-specific checking and Stitch can provide an optional synthetic mockup, subject to their own permissions and quota. None substitutes for approval or actual UI QA.

## Procedure

1. Read the local AGENTS.md and existing DESIGN.md (root or docs/); recover approved decisions and relevant implementation tokens. Do not create a second design contract.
2. When no contract exists, propose a draft using the template. For an existing contract, suggest only the missing sections, not a restyle. Use at most a small relevant external reference if it materially helps; do not bulk-import files, transmit private data or copy protected branding/assets. Avoid files with uncertain terms, including Pro analyses.
3. Present the proposed contract or small change to the owner before writing or implementing. Record the approved reference; respect task scope, permissions and existing UI behavior.
4. Use appropriate existing tools to verify responsive, interaction, accessibility and theme criteria. Report actual tests and gaps; screenshots or mockups alone do not prove functional quality. Link the evidence in the existing handoff. No new integrations, network API, spending, CI, merge or publication without explicit authorization.

## Español

Awesome DESIGN.md es una colección opcional de análisis de diseño: sirve como referencia de qué decisiones conviene documentar, no implica instalar un plugin, conectar un servicio ni rediseñar automáticamente una aplicación. La licencia MIT de la raíz no garantiza derechos sobre cada análisis: en la revisión indicada, entradas como Basecamp y Algolia declaran DESIGN.md Pro, una licencia propia de getdesign.md y requisitos de atribución. No copiamos análisis, tokens ni activos de marca; no usamos Pro, API, suscripción ni gastos. Se comprueba cada licencia específica y se descarta material dudoso.

La plantilla portable original define requisitos, identidad, tokens, diseño responsive, componentes, estados, accesibilidad, interacción y evidencias. Complementa Frontend Design, Android Skills y Stitch según la fase y los permisos. Un DESIGN.md aprobado conserva su autoridad: en proyectos existentes se propone solo completar lo que falta y no se cambia el estilo sin aprobación. Las pruebas reales de interfaz siguen siendo necesarias; una maqueta aislada no demuestra calidad funcional. El procedimiento operativo está en inglés; esta sección explica su propósito sin duplicar instrucciones.
