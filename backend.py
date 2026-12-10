import datetime
from enum import Enum


class EstadoOrden(str, Enum):
    POR_REVISION = "Por revisión"
    EN_REVISION = "En revisión"
    COTIZACION_ENVIADA = "Cotización enviada"
    EJECUTANDO = "Ejecutando mantenimiento"
    FINALIZADO = "Finalizado"

ordenes_trabajo = []
contador_serial = 1
contador_id = 1

def crear_orden(cliente, equipo, descripcion):
    global contador_serial, contador_id
    fecha_ingreso = datetime.date.today().isoformat()
    orden = {
        "id": contador_id,
        "serial": f"{contador_serial:05}",
        "cliente": cliente,
        "equipo": equipo,
        "descripcion": descripcion,
        "fecha_ingreso": fecha_ingreso,
        "fecha_cotizacion": "",
        "fecha_inicio_mantenimiento": "",
        "fecha_entrega": "",
        "duracion_mantenimiento": "",
        "estado": "EstadoOrden.POR_REVISION.value"
    }
    ordenes_trabajo.append(orden)
    contador_serial += 1
    contador_id += 1

def listar_ordenes():
    return ordenes_trabajo

def actualizar_orden(id_orden, nuevo_estado):
    for orden in ordenes_trabajo:
        if orden['id'] == id_orden:
            orden['estado'] = nuevo_estado
            fecha_actual = datetime.date.today().isoformat()

            if nuevo_estado == EstadoOrden.COTIZACION_ENVIADA:
                orden['fecha_cotizacion'] = fecha_actual
            elif nuevo_estado == EstadoOrden.EJECUTANDO:
                orden['fecha_inicio_mantenimiento'] = fecha_actual
            elif nuevo_estado == EstadoOrden.FINALIZADO:
                orden['fecha_entrega'] = fecha_actual
                if orden['fecha_inicio_mantenimiento']:
                    fecha_inicio = datetime.datetime.strptime(orden['fecha_inicio_mantenimiento'], "%Y-%m-%d")
                    fecha_entrega = datetime.datetime.strptime(orden['fecha_entrega'], "%Y-%m-%d")
                    orden['duracion_mantenimiento'] = (fecha_entrega - fecha_inicio).days
            return True
    return False

def eliminar_orden(id_orden):
    global ordenes_trabajo
    ordenes_trabajo = [orden for orden in ordenes_trabajo if orden['id'] != id_orden]

def buscar_ordenes(filtro):
    # Si el filtro es None o está vacío (o solo tiene espacios), devuelve todas las órdenes
    if filtro is None or not filtro.strip():
        return ordenes_trabajo

    # Quita espacios al inicio y al final
    filtro = filtro.strip()

    return [
        orden for orden in ordenes_trabajo
        if filtro.lower() in orden['cliente'].lower() or filtro in orden['serial']
    ]