| R1 | Código duplicado (sacar el ID de línea) | gui.py Linea 45 y Linea 78 | Extraer `obtener_id_seleccionado()`| |
| R2 | Cadena mágicas para estados | gui.py: Linea 110: Linea 40 | Enum `EstadoOrden` | |
| R3 | Orden como diccionario sin estructura (11 claves) | backend.py: Linea 11: Linea: 21 | `@dataclass Orden`| |
| R4 | Variables globales (ordenes_trabajo y contadores) | backend.py: L5–L7 (definición); L__ (global) | Clase `GestorOrdenes` | |
| R5 | Función con varias responsabilidades y cadena if/elif | backend.py: L40–L65 (if/elif: L45–L58; duración: L60) | Extraer `registrar_fecha_estado()` y `calcular_duracion()` | |
| R6 | Función larga (60 líneas) y 6 widgets declarados como global | gui.py: L10–L70 (global: L12) | Convertir en clase `AppOrdenes`, un método por panel | |}
| R7 | F-string largo para mostrar la orden, mezclado con la GUI | gui.py: L__ | Mover el formato a `Orden.resumen()` | |