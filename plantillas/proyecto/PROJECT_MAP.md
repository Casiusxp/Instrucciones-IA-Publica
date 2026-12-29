# Mapa de proyecto

> Este mapa sirve para localizar código sin recorrer el repositorio. Completar rutas reales; no inventar archivos. No listar cada archivo.

| ID / módulo | Responsabilidad | Entrada o símbolo | Dependencias directas / datos | Pruebas relevantes |
|---|---|---|---|---|
| M01 | [FUNCIÓN] | [RUTA#SÍMBOLO] | [RUTAS / TABLAS] | [RUTA / JOB] |
| M02 | [FUNCIÓN] | [RUTA#SÍMBOLO] | [RUTAS / TABLAS] | [RUTA / JOB] |

## Puntos transversales

- Arranque: [RUTA]
- Configuración/build: [RUTA Y COMANDOS]
- Autenticación/autorización: [RUTA]
- Persistencia/migraciones: [RUTA Y ENTORNO, SIN SECRETOS]
- UI responsive/diseño: [RUTA]
- Validación/CI: [WORKFLOW, COMANDOS, POLÍTICA DE TEST]
- Despliegue: [DOCUMENTACIÓN Y DESTINOS AUTORIZADOS]

## Cómo localizar una tarea
Usa ID del módulo + símbolo o ruta; mira PROJECT_STATE.md y TODO.md.
Si el mapa no coincide con código, corrige el mapa tras comprobarlo.
Actualiza únicamente entradas afectadas por el cambio.
