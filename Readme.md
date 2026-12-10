# Sistema de Órdenes de Mantenimiento 

Este es un sistema de gestión de órdenes de mantenimiento desarrollado en Python, utilizando **CustomTkinter** para la interfaz gráfica. Permite la creación, actualización, búsqueda y seguimiento de órdenes de trabajo de manera organizada y profesional.

## Características principales
- Registro de órdenes de mantenimiento con datos del cliente y descripción del equipo.
- Asignación automática de serial (5 dígitos, secuencial).
- Estados de seguimiento: Por revisión, En revisión, Cotización enviada, Ejecutando mantenimiento, Finalizada.
- Registro de fechas clave: ingreso, cotización enviada, inicio de mantenimiento, entrega.
- Cálculo automático de duración del mantenimiento.
- Búsqueda de órdenes por nombre del cliente o número de serial.
- Interfaz moderna y profesional con **CustomTkinter**.

## Requisitos
- Python 3.10 o superior
- customtkinter
- git (para clonar el repositorio)

### Instalación de dependencias:
```bash
pip install customtkinter

# Sistema de Gestión – Documentación del Proyecto

## 1. Descripción del proyecto

Este repositorio contiene el código fuente del sistema. Su objetivo es facilitar el desarrollo, mantenimiento y actualización del software mediante el uso de Python y Git.

Este documento explica cómo configurar el entorno de trabajo, instalar las dependencias, ejecutar el programa y contribuir al proyecto utilizando ramas y Pull Requests.

## 2. Requisitos previos

Antes de comenzar, es necesario tener instaladas las siguientes herramientas:

- **Python 3.13:** lenguaje de programación utilizado para ejecutar el sistema.
- **Git:** herramienta para controlar las versiones del código.
- **Visual Studio Code (recomendado):** editor de código para trabajar en el proyecto.
- **GitHub:** plataforma donde se encuentra alojado el repositorio.

Se puede verificar la instalación desde una terminal:

```bash
python --version
git --version
```

## 3. Instalación del proyecto

### Paso 1. Clonar el repositorio

Abrir una terminal y ejecutar:

```bash
git clone [URL_DEL_REPOSITORIO](https://github.com/ErikGavilan/sistema-mantenimiento-impofer)
```

Ingresar a la carpeta del proyecto:

```bash
cd NOMBRE_DEL_PROYECTO
```

### Paso 2. Crear un entorno virtual

Se recomienda crear un entorno virtual para mantener aisladas las dependencias del proyecto.

```bash
python -m venv venv
```
o 

Ctrl + shift + p -> Python: create Enviorement 

Activar el entorno virtual:

**Windows:**

```bash
venv\Scripts\activate
```

## 3. Ejecución del sistema

Una vez instaladas las dependencias, ejecutar el siguiente comando desde la carpeta principal del proyecto:

```bash
python main.py
```

Este comando inicia la aplicación y ejecuta el archivo principal del sistema.

**Importante:** antes de ejecutar el programa, verificar que el entorno virtual esté activado y que todas las dependencias estén instaladas.

## 4. Flujo de trabajo y contribución al proyecto

Para mantener organizado el código y evitar modificaciones directas sobre la rama principal, todos los integrantes deben trabajar mediante ramas independientes y Pull Requests.

### Paso 1. Actualizar la rama principal

Antes de comenzar cualquier modificación, actualizar el repositorio local:

```bash
git pull origin main
```

### Paso 2. Crear una rama de trabajo

Crear una rama nueva para desarrollar una funcionalidad o corregir un error.

```bash
git checkout -b nombre-de-la-rama
```

Ejemplos:

```bash
git checkout -b feature/nuevo-modulo
git checkout -b fix/correccion-error
```

### Paso 3. Realizar los cambios

Modificar los archivos necesarios y comprobar que el sistema continúe funcionando correctamente.

Ejecutar las pruebas disponibles y verificar que no se hayan generado errores.

### Paso 4. Guardar los cambios (Commit)

Agregar los archivos modificados:

```bash
git add .
```

Registrar los cambios con un mensaje descriptivo:

```bash
git commit -m "Descripción de los cambios realizados"
```

Ejemplo:

```bash
git commit -m "Agrega módulo de gestión de usuarios"
```

### Paso 5. Enviar la rama a GitHub

Subir la rama de trabajo al repositorio remoto:

```bash
git push origin nombre-de-la-rama
```

### Paso 6. Crear un Pull Request

Desde GitHub:

1. Ingresar al repositorio.
2. Seleccionar la opción **Compare & pull request**.
3. Verificar que la rama de origen sea la rama de trabajo y que la rama de destino sea `main`.
4. Escribir un título y una descripción de los cambios realizados.
5. Crear el Pull Request.
6. Esperar la revisión y aprobación correspondiente.

### Paso 7. Revisar y fusionar los cambios

Una vez aprobado el Pull Request, se realiza la fusión (Merge) hacia la rama principal `main`.

Después de completar la fusión, el código actualizado estará disponible para todos los integrantes del equipo.

**Importante:** no se deben realizar modificaciones directamente sobre `main`. Todos los cambios deben pasar por un Pull Request.

## 5. Buenas prácticas de desarrollo

Para mantener la calidad y organización del proyecto, se recomienda:

- Utilizar nombres descriptivos para las ramas.
- Escribir mensajes de commit claros.
- Mantener actualizado el repositorio local.
- Probar los cambios antes de crear un Pull Request.
- No subir contraseñas, claves privadas ni información sensible.
- No subir el entorno virtual `venv` al repositorio.
- Documentar las nuevas funcionalidades y modificaciones.
- Mantener actualizado el archivo `requirements.txt` cuando se agreguen dependencias.

## 6. Documentación de historias de usuario

Para conocer los requerimientos, funcionalidades y necesidades del sistema, consultar el siguiente documento:

[Consultar Historias de Usuario](Historias.md)

Este archivo contiene la documentación de las historias de usuario asociadas al desarrollo del proyecto.

## 7. Comandos Git de referencia

| Comando | Función |
|---|---|
| `git status` | Consultar el estado del repositorio. |
| `git pull origin main` | Actualizar la rama principal local. |
| `git branch` | Consultar las ramas existentes. |
| `git checkout -b nombre` | Crear y cambiar a una nueva rama. |
| `git add .` | Preparar los cambios. |
| `git commit -m "mensaje"` | Registrar los cambios. |
| `git push origin nombre` | Subir la rama a GitHub. |
| `git checkout main` | Cambiar a la rama principal. |

---

**Objetivo de esta documentación:** permitir que cualquier integrante del equipo pueda instalar, ejecutar, comprender y mantener el sistema siguiendo un procedimiento organizado y estandarizado.
