# Historias de Usuario — Sistema de Órdenes de Mantenimiento

Historias de usuario del mantenimiento del sistema, con el tipo de mantenimiento, el responsable y la rama donde se implementa.

| ID | Tipo de mantenimiento | Responsable | Rama | Estado |
|----|----------------------|-------------|------|--------|
| HU-01 | Adaptativo | Erik Gavilán | `refactor/quitar-impofer` | Fusionada (PR #1) |
| HU-02 | Preventivo | Jhonatan Moreno | `fix/id-duplicado-y-gitignore` | Fusionada (PR #2) |
| HU-03 | Correctivo | Jhonatan Moreno | `fix/id-duplicado-y-gitignore` | Fusionada (PR #2) |
| HU-04 | Perfectivo | Kevin Suarez | `feature/validacion-busqueda` | Fusionada (PR #3) |
| HU-05 | Perfectivo (documentación) | Kevin Suarez | `docs/readme-ejecucion` | Fusionada (PR #4) |
| HU-06 | Preventivo (refactorización) | Jhonatan Moreno | `docs/malos-olores`, `chore/limpieza-v2` | Fusionada (PR #7) |
| HU-07 | Preventivo (pruebas) | Kevin Suarez | `test/pruebas-backend` | Fusionada (PR #5) |
| HU-08 | Perfectivo (refactorización) | Kevin Suarez | `refactor/backend` | Fusionada (PR #6) |
| HU-09 | Perfectivo (refactorización) | Erik Gavilán | `refactor/gui` | Fusionada (PR #8) |

---

## HU-01 — Quitar la referencia a IMPOFER del título de la ventana

**Como** administrador del taller, **quiero** que la ventana muestre un título genérico, **para** poder reutilizar el sistema en otros talleres sin referencias a una empresa específica.

**Criterios de aceptación**
- El título de la ventana es "Sistema de Órdenes de Trabajo".
- No quedan referencias a IMPOFER en la interfaz.

---

## HU-02 — Configurar `.gitignore` del proyecto

**Como** desarrollador del equipo, **quiero** que el repositorio ignore archivos compilados, entornos virtuales y configuración de editores, **para** mantener un historial limpio y evitar conflictos entre integrantes.

**Criterios de aceptación**
- `.gitignore` excluye `__pycache__/`, `*.pyc`, `venv/`, `.venv/`, `.vscode/` y `.idea/`.
- `git status` no muestra `__pycache__/` después de ejecutar el programa.

---

## HU-03 — Evitar IDs duplicados y confirmar antes de eliminar

**Como** técnico de mantenimiento, **quiero** que cada orden tenga un ID único aunque se eliminen otras, y que el sistema me pida confirmación antes de borrar, **para** no actualizar ni eliminar la orden equivocada.

**Criterios de aceptación**
- Si se crean las órdenes 1 y 2, se elimina la 1 y se crea otra, la nueva recibe ID 3 (antes recibía ID 2 y quedaba duplicada).
- Al pulsar "Eliminar Orden Seleccionada" aparece un diálogo Sí/No; con "No" la orden no se borra.

---

## HU-04 — Validar la búsqueda de órdenes

**Como** recepcionista, **quiero** que el sistema me avise si busco con el campo vacío y que pueda volver a ver todas las órdenes, **para** encontrar órdenes sin confusiones.

**Criterios de aceptación**
- Si el campo de búsqueda está vacío, se muestra un mensaje y se lista todo.
- La búsqueda ignora espacios al inicio y al final.

---

## HU-05 — Documentar ejecución y flujo de ramas en el Readme

**Como** nuevo integrante del equipo, **quiero** que el `Readme.md` explique cómo instalar, ejecutar (`python main.py`) y contribuir con ramas y Pull Requests, **para** poder hacer mantenimiento al sistema sin depender de otra persona.

**Criterios de aceptación**
- El Readme incluye instalación de dependencias y ejecución con `python main.py`.
- El Readme describe el flujo: `git pull origin main` → crear rama → commit → push → Pull Request → fusión en `main`.
- El Readme enlaza a `HISTORIAS.md`.

---

## HU-06 — Identificar los malos olores del código

**Como** desarrollador, **quiero** identificar los malos olores del código, **para** saber qué partes refactorizar.

**Criterios de aceptación**
- `docs/malos-olores.md` lista los malos olores R1–R7 con el archivo, las líneas y la refactorización que corrige cada uno.
- Al cerrar la refactorización, cada mal olor enlaza el commit que lo corrigió.

---

## HU-07 — Pruebas automatizadas del backend

**Como** desarrollador, **quiero** pruebas automatizadas del backend, **para** refactorizar sin romper nada.

**Criterios de aceptación**
- `tests/test_backend.py` prueba creación, IDs y seriales, fechas por estado, duración, búsqueda y eliminación.
- `python -m unittest -v` pasa antes y después de cada refactorización.

---

## HU-08 — Modelo `Orden` y estados como Enum

**Como** desarrollador, **quiero** un modelo `Orden` y los estados como Enum, **para** evitar errores de tipeo.

**Criterios de aceptación**
- Las órdenes son objetos `Orden` (`@dataclass`) y no diccionarios.
- Los estados salen de `EstadoOrden`; no hay textos de estado escritos a mano.
- No quedan variables globales: el estado vive en `GestorOrdenes`.

---

## HU-09 — GUI organizada en una clase sin código duplicado

**Como** desarrollador, **quiero** la GUI organizada en una clase sin código duplicado, **para** que sea más fácil de cambiar.

**Criterios de aceptación**
- `gui.py` usa la clase `AppOrdenes` con un método por panel y sin `global`.
- El ID seleccionado se obtiene con una sola función, `obtener_id_seleccionado()`.
- La ventana se ve y funciona igual que antes de refactorizar.
