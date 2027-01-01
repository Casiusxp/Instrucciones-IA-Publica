# Archivo: instalación y pilotos de herramientas

[English](../en/docs/archivo/herramientas-pilotos.md) · Español

Detalle de consulta puntual; la selección vigente está en [herramientas](../../guias/herramientas.md). Consultado el 27/12/2026: comprobar versiones antes de usarlo. Nada de esto autoriza a instalar.

## Headroom: piloto, no despliegue permanente

El proyecto ofrece compresión de texto estructurado y resultados de herramientas mediante biblioteca, MCP o proxy. El mayor beneficio esperado se concentra en datos repetitivos; sus cifras públicas son mediciones de sus autores, no garantía para este proyecto ni equivalencia con cuotas de suscripción.

Primero aplicar filtrado local ([eficiencia](../../guias/eficiencia.md)), después, si persiste una carga relevante, autorizar un piloto con datos ficticios y una versión identificada. Comparar un control sin compresión y el mismo caso con ella: modelo, entrada/salida real, tiempo, precisión, errores detectados y evidencia preservada. Conservar los logs originales y acceso a los datos omitidos; no comprimir de forma destructiva un diff de seguridad, una pauta crítica ni pruebas decisivas. Desactivar si omite evidencia, aumenta consumo o compromete funcionamiento. No redirigir las credenciales de Claude/Codex ni tráfico real a un proxy sin autorización, ni activar API facturables o eludir límites de un proveedor. No asumir que una integración CLI funciona en la aplicación web.

## Qué instalar manualmente

En Claude Code, si el complemento no está ya presente, instalar primero Setup desde el marketplace oficial:

```text
/plugin install claude-code-setup@claude-plugins-official
```

Uso: pedir «Recomienda mejoras de configuración para este repositorio en solo lectura; no apliques ninguna». Verificar que la herramienta no modifica archivos.

Si se decide hacer el piloto de Task Observer, inspeccionar primero el repositorio y su versión; instalar el plugin solo en el proyecto de prueba a través de la interfaz de Plugins/marketplaces compatible, o en Claude Code CLI según su documentación:

```text
/plugin marketplace add rebelytics/one-skill-to-rule-them-all
/plugin install task-observer@one-skill-to-rule-them-all
```

Recargar plugins o abrir otra sesión y verificar su alcance. No asumir que la interfaz web admite idénticos comandos. Para un entorno cloud-only usar exclusivamente su entorno de pruebas; no ejecutar comandos en el ordenador del propietario sin permiso. Si la función requiere pagos, accesos nuevos o almacenamiento externo, detenerse. Mantener Security Guidance y los plugins ya útiles (p. ej. Playwright cuando haya pruebas de navegador y frontend-design cuando proceda), sin repetir instalaciones. No modificar controles de seguridad ni activar modelos de revisión extra sin autorización.

## Reservar para casos concretos

- [Elephant-Goldfish](https://github.com/google/elephant-goldfish-model): revisión independiente en decisiones arquitectónicas complejas, como cuentas y sincronización; no duplicar los relevos ordinarios. Ver [procedimiento](../../guias/opcional/arquitectura-diseno.md).
- [21st.dev MCP](https://github.com/21st-dev/claude-code-plugin): catálogo de referencias y componentes de interfaz; reservar para la fase gráfica aprobada, únicamente acceso gratuito. Ver [procedimiento](../../guias/opcional/arquitectura-diseno.md).
- [Unslop](https://github.com/heydamir/unslop): posible revisión visual puntual; preservar el diseño aprobado, no activar generación facturable.
- [Agent Reach](https://github.com/Panniantong/Agent-Reach): evaluar únicamente si un proyecto de vigilancia exige fuentes web/sociales no accesibles por medios existentes, con privacidad, permisos y términos comprobados.
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute): aplazado por complejidad, credenciales, posible desvío de datos y costes variables. No conectar cuentas o sustituir modelos sin consentimiento; una oferta de cuota gratuita no es garantía de ausencia de coste.
- [ECC](https://github.com/affaan-m/ECC): reutilizar selectivamente ideas/skills auditadas, no instalar el paquete completo ni multiplicar hooks. AgentShield es un candidato específico para auditoría local.
