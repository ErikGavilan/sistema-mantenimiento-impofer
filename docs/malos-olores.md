# Malos olores del código (Fase 1)

Responsable: Jhonatan Moreno · Rama: `docs/malos-olores` (PR #7)

Las líneas corresponden al código **antes** de refactorizar (commit [81e3e3b](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/81e3e3b)). La última columna enlaza el commit que corrigió cada mal olor.

| # | Mal olor | Archivo y líneas (código original) | Refactorización | Commit que lo corrige |
|---|---|---|---|---|
| R1 | Código duplicado: el mismo bloque saca el ID de la línea seleccionada | `gui.py`: L35–41 (`actualizar_estado_gui`) y L49–55 (`eliminar_orden_gui`) | Extraer `obtener_id_seleccionado()` | [e711edc](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/e711edc) |
| R2 | Cadena de condicionales `if/elif` para asignar la fecha según el estado | `backend.py`: L36–45 | Diccionario `CAMPO_FECHA_POR_ESTADO` | [c89ffa3](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/c89ffa3) |
| R3 | La orden es un diccionario sin estructura (11 claves) | `backend.py`: L10–22 | `@dataclass Orden` con `resumen()` | [f80f7ed](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/f80f7ed) |
| R4 | Variables globales (`ordenes_trabajo` y contadores) | `backend.py`: L3–5 (definición); `global` en L8 y L50 | Clase `GestorOrdenes` | [f80f7ed](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/f80f7ed) |
| R5 | Función con varias responsabilidades (estado, fechas y duración) | `backend.py`: L30–47 (`actualizar_orden`) | Extraer `_registrar_fecha_estado()` y `calcular_duracion()` | [c89ffa3](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/c89ffa3) |
| R6 | Función larga (60 líneas) y 6 widgets declarados como `global` | `gui.py`: L72–132 (`iniciar_gui`); `global` en L73 | Clase `AppOrdenes` con un método por panel | [e711edc](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/e711edc) |
| R7 | Estados escritos como cadenas de texto en varios archivos | `backend.py`: L21, L36, L38, L40; `gui.py`: L110 | Enum `EstadoOrden` | [632ef6c](https://github.com/ErikGavilan/sistema-mantenimiento-impofer/commit/632ef6c) |

Verificación: las pruebas de `tests/test_backend.py` pasan antes y después de la refactorización (`python -m unittest -v`).
