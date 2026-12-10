import datetime
from enum import Enum


class EstadoOrden(str, Enum):
    POR_REVISION = "Por revisión"
    EN_REVISION = "En revisión"
    COTIZACION_ENVIADA = "Cotización enviada"
    EJECUTANDO = "Ejecutando mantenimiento"
    FINALIZADO = "Finalizado"
CAMPO_FECHA_POR_ESTADO = {
    EstadoOrden.COTIZACION_ENVIADA.value: "fecha_cotizacion",
    EstadoOrden.EJECUTANDO.value: "fecha_inicio_mantenimiento",
    EstadoOrden.FINALIZADO.value: "fecha_entrega",
    }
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
        "estado": EstadoOrden.POR_REVISION.value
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
            registrar_fecha_estado(orden, nuevo_estado)
            return True
    return False

def registrar_fecha_estado(orden, estado):
    campo = CAMPO_FECHA_POR_ESTADO.get(estado)
    if campo is None:
        return
    orden[campo] = hoy()
    if estado == EstadoOrden.FINALIZADO and orden['fecha_inicio_mantenimiento']:
        orden['duracion_mantenimiento'] = calcular_duracion(
            orden['fecha_inicio_mantenimiento'], orden['fecha_entrega'])

def hoy():
    return datetime.date.today().isoformat()

def calcular_duracion(fecha_inicio, fecha_fin):
    inicio = datetime.date.fromisoformat(fecha_inicio)
    fin = datetime.date.fromisoformat(fecha_fin)
    return (fin - inicio).days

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