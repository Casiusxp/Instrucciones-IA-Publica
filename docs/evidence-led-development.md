# Focused evidence-led development

[Español](#desarrollo-focalizado-basado-en-evidencia)

This optional guide refines existing engineering prompts P07/P08/P09/P10/P12 and the manual audit and validation skills. Read it only when a complex or uncertain change benefits; routine changes need no extra guide or ceremony.

| Principle | Existing coverage | Refinement |
|---|---|---|
| Planning | One task, acceptance criteria, approved scope | Clarify material ambiguity only; brief file/test/risk plan for nontrivial changes |
| TDD | Real code, targeted regression tests | Observe the intended RED before the implementation when feasible, smallest GREEN, necessary refactor only |
| Debugging | Reproduction, causes, two failed attempts stop | One variable per hypothesis and evidence-led rejection; no blind suite runs |
| Review | Independent auditor, exact SHA, severity | P1/P2 gate only affected integration; council consensus is not evidence |
| Verification | Reuse valid CI, risk-based coverage | Verify after final delta, prove matching evidence fingerprint and report actual limits |

Synthetic demonstration: an isolated function incorrectly accepts duplicate event IDs. A regression test fails for the expected duplicate-count assertion on unchanged code; a minimal fix makes that test pass. No project code, service, network or CI is involved. Observed in Python's standard-library unittest: intended RED 1/1 failed (3 != 2), distinct-ID control 1/1 passed; after the one-line fix GREEN 2/2 passed. The example illustrates the procedure, not validation of a real application.

The refinement adapts broad workflow ideas independently from [Superpowers 7.1.0 at commit 522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195), whose [MIT license](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) was checked. No upstream text, code, plugin, hooks, telemetry or APIs are incorporated or installed. No claim is made about token savings or upstream runtime behaviour.

---

# Desarrollo focalizado basado en evidencia

Esta guía opcional afina los prompts de ingeniería P07/P08/P09/P10/P12 y las skills manuales de auditoría y validación. Se consulta solamente si un cambio complejo o incierto se beneficia; los cambios rutinarios no necesitan guía adicional ni ceremonia.

| Principio | Cobertura existente | Precisión |
|---|---|---|
| Planificación | Una tarea, criterios de aceptación, alcance aprobado | Aclarar solo ambigüedad relevante; plan breve de archivos, pruebas y riesgos |
| TDD | Código real y regresiones dirigidas | Observar el RED esperado antes de implementar cuando sea viable, GREEN mínimo y refactor necesario |
| Depuración | Reproducción, causas y parada tras dos intentos fallidos | Una variable por hipótesis y descarte por evidencia; no lanzar suites a ciegas |
| Auditoría | Auditor independiente, SHA exacto y gravedad | P1/P2 bloquean integración afectada; consenso no es evidencia |
| Verificación | Reutilizar CI válida y ampliar por riesgo | Verificar delta final, acreditar huella de evidencia coincidente e informar límites reales |

Demostración sintética: una función aislada acepta duplicados por error. La prueba de regresión falla por la aserción esperada sobre el recuento en código sin modificar; un arreglo mínimo la hace pasar. No intervienen código de proyectos, servicios, red ni CI. Resultado observado con unittest de la biblioteca estándar de Python: RED esperado 1/1 falló (3 != 2), control con IDs distintos 1/1 pasó; tras el arreglo de una línea GREEN 2/2 pasó. El ejemplo ilustra el procedimiento, no valida una app real.

Se adaptan de forma independiente ideas generales de [Superpowers 7.1.0 en commit 522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195), cuya [licencia MIT](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) se verificó. No se incorpora ni instala texto, código, plugin, hooks, telemetría o APIs de origen. No se atribuye ahorro de tokens ni comportamiento de ejecución no comprobado.
