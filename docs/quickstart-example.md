# Ejemplo de cinco minutos: dos IA, una tarea

[English version](en/quickstart-example.md) · [Reglas esenciales](../AGENTS.md) · [Eficiencia](../guias/eficiencia.md) · [Protocolo de relevo](../guias/relevo.md)

Recorrido ficticio para leer en unos cinco minutos, no una ejecución medida ni una medición de ahorro. Código, resultados de pruebas, SHA, identificadores y fechas son ilustrativos. No requiere repositorio real, agente, credenciales, datos personales ni servicio de pago.

## Minuto 1 — Definir la tarea una vez

Imagina una pequeña herramienta de inventario. El propietario pide rechazar nombres de inventario vacíos con un error específico, sin cambiar el comportamiento de nombres válidos.

- Alcance: solo `inventory.py` y `tests/test_inventory.py`.
- Aceptación: rechazar nombres vacíos y formados solo por espacios; conservar los válidos.
- IA A implementa; IA B audita de forma independiente. El propietario decide fusión y publicación.
- Autorización explícita de cambios y pruebas locales, y de commit/push de rama aislada y comentarios en la issue solo si no pueden disparar Actions. Sin permiso para fusionar, desplegar, gastar ni activar CI.
- Issue ficticia #1, sin reservas ni PR solapadas, y rama basada en el SHA ficticio indicado abajo.

Leer AGENTS.md local, secciones pertinentes del checkpoint/mapa y los dos archivos. No recuperar chats completos.

## Minuto 2 — IA A reserva, implementa y entrega

IA A publica la siguiente reserva ilustrativa antes de editar, la relee, verifica que no haya ninguna anterior solapada y trabaja en su rama.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA A, implementador
Etapa: TOMADO
Reserva: IA A; inventory.py, tests/test_inventory.py; caduca 2030-01-02 10:00 UTC
Dictamen: NO APLICA
Base y HEAD: 1111111111111111111111111111111111111111 / 1111111111111111111111111111111111111111
Hecho/hallazgos: reserva comprobada, sin solapes
Evidencia: comprobación ficticia de reservas y referencias
Autorización del propietario: cambios y pruebas locales, commit/push aislado y comentarios sin disparar Actions; autorización ficticia de la tarea #1
Siguiente: IA A, implementar y probar
```

IA A añade una validación mínima y prueba los tres casos de aceptación. Ejemplo: rechazar una cadena si `not name.strip()`, sin modificar los nombres válidos. Imaginemos que las tres pruebas focales pasan y la rama tiene un nuevo commit. El siguiente relevo libera la reserva.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA A, implementador
Etapa: IMPLEMENTADO
Dictamen: NO APLICA
Base y HEAD: 1111111111111111111111111111111111111111 / 2222222222222222222222222222222222222222
Hecho/hallazgos: inventory.py y tests/test_inventory.py; validación y tres casos de aceptación
Evidencia: 3/3 pruebas focales (resultado ficticio); sin CI ni regresión completa
Autorización del propietario: NINGUNA para integrar, publicar, gastar o activar CI
Siguiente: IA B, auditar HEAD exacto y el delta; sin editar
```

## Minuto 3 — IA B retoma desde el relevo

IA B verifica base y HEAD, examina el diff de dos archivos y la evidencia enlazada para ese código y entorno. No vuelve a implementar ni pide pegar la conversación de IA A. Ejecuta pruebas adicionales solo si hacen falta para resolver un vacío de evidencia o riesgo, sin omitir validaciones necesarias.

Si HEAD difiere, detenerse y establecer el alcance correcto. Si hay un hallazgo necesario, devolver REQUIERE CAMBIOS; IA A reserva de nuevo y corrige, e IA B revisa el nuevo delta.

## Minuto 4 — IA B devuelve el dictamen técnico

Supongamos que no hay defectos en el alcance focal, pero no se ha demostrado la regresión completa ni CI.

```text
IA-RELEVO v1
Issue/PR: #1 (ficticio)
Emisor: IA B, auditor
Etapa: AUDITADO
Dictamen: APROBADO CON OBSERVACIONES
Base y HEAD: 1111111111111111111111111111111111111111 / 2222222222222222222222222222222222222222
Hecho/hallazgos: delta coherente con los tres criterios; sin cambios de código del auditor
Evidencia: evidencia focal revisada (ficticia); regresión completa y CI no demostradas
Autorización del propietario: NINGUNA
Siguiente: coordinador, pedir al propietario decisión sobre validación restante; no integrar
```

No hay fusión, publicación ni CI automáticas. Si el propietario autoriza posteriormente la fusión, un integrador autorizado que no haya implementado esa PR debe comprobar base, HEAD, evidencia y autorización exactos. En otro caso queda pendiente.

## Minuto 5 — Saber qué se evita, no cuánto se ahorra

| Sin relevo compartido | Con este flujo |
|---|---|
| Ambas IA implementan o investigan lo mismo | Una implementación, una auditoría independiente |
| Pegar las conversaciones y releer todo el repo | Archivos acotados, checkpoint, diff y evidencia pertinente |
| Repetir pruebas por cambiar de IA | Reutilizar evidencia aplicable y cubrir lo que falte |
| Confundir dictamen y permiso de fusión | Esperar autorización expresa y comprobarla |

Ilustra menos acciones duplicadas, no una reducción medida de tokens, tiempo o coste. En un piloto real, anotar cuota visible antes/después, duración, modelo, pruebas, resultado y alcance comparable; no deducir ahorro por longitud de mensajes. Ver [control de cuota](../guias/eficiencia.md#5-control-de-cuota).

Sin cambio de etapa o SHA no hay nuevo comentario de relevo. Sin acceso a eventos, consultar una vez al inicio de sesión asignada o cuando se pida; no sondear en bucle. Las barreras reales están en el [protocolo canónico](../guias/relevo.md).
