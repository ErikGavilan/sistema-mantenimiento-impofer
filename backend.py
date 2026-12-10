import datetime
from dataclasses import dataclass, asdict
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


@dataclass
class Orden:
    id: int
    serial: str
    cliente: str
    equipo: str
    descripcion: str
    fecha_ingreso: str
    fecha_cotizacion: str = ""
    fecha_inicio_mantenimiento: str = ""
    fecha_entrega: str = ""
    duracion_mantenimiento: object = ""
    estado: str = EstadoOrden.POR_REVISION.value

    def resumen(self):
        return (
            f"ID: {self.id} | Serial: {self.serial} | "
            f"Cliente: {self.cliente} | Equipo: {self.equipo} | "
            f"Estado: {self.estado} | Ingreso: {self.fecha_ingreso} | "
            f"Cotización: {self.fecha_cotizacion} | "
            f"Inicio Mto: {self.fecha_inicio_mantenimiento} | "
            f"Entrega: {self.fecha_entrega} | "
            f"Duración: {self.duracion_mantenimiento} días"
        )
    
def hoy():
    return datetime.date.today().isoformat()

def calcular_duracion(fecha_inicio, fecha_fin):
    inicio = datetime.date.fromisoformat(fecha_inicio)
    fin = datetime.date.fromisoformat(fecha_fin)
    return (fin - inicio).days

   
class GestorOrdenes:

    def __init__(self):
        self._ordenes = []
        self._siguiente_id = 1

    def crear(self, cliente, equipo, descripcion):
        orden = Orden(
            id=self._siguiente_id,
            serial=f"{self._siguiente_id:05}",
            cliente=cliente,
            equipo=equipo,
            descripcion=descripcion,
            fecha_ingreso=hoy(),
        )
        self._ordenes.append(orden)
        self._siguiente_id += 1
        return orden

    def listar(self):
        return list(self._ordenes)

    def obtener(self, id_orden):
        for orden in self._ordenes:
            if orden.id == id_orden:
                return orden
        return None

    def actualizar_estado(self, id_orden, nuevo_estado):
        orden = self.obtener(id_orden)
        if orden is None:
            return False
        orden.estado = nuevo_estado
        self._registrar_fecha_estado(orden, nuevo_estado)
        return True

    def _registrar_fecha_estado(self, orden, estado):
        campo = CAMPO_FECHA_POR_ESTADO.get(estado)
        if campo is None:
            return
        setattr(orden, campo, hoy())
        if estado == EstadoOrden.FINALIZADO and orden.fecha_inicio_mantenimiento:
            orden.duracion_mantenimiento = calcular_duracion(
                orden.fecha_inicio_mantenimiento, orden.fecha_entrega)

    def eliminar(self, id_orden):
        self._ordenes = [o for o in self._ordenes if o.id != id_orden]

    def buscar(self, filtro):
        if filtro is None or not filtro.strip():
            return self.listar()
        filtro = filtro.strip()
        return [o for o in self._ordenes
                if filtro.lower() in o.cliente.lower() or filtro in o.serial]


# Funciones de compatibilidad: la GUI actual las sigue usando.
# Se eliminan en la limpieza final, cuando Erik cambie la GUI.
_gestor = GestorOrdenes()


def crear_orden(cliente, equipo, descripcion):
    _gestor.crear(cliente, equipo, descripcion)


def listar_ordenes():
    return [asdict(o) for o in _gestor.listar()]


def actualizar_orden(id_orden, nuevo_estado):
    return _gestor.actualizar_estado(id_orden, nuevo_estado)


def eliminar_orden(id_orden):
    _gestor.eliminar(id_orden)


def buscar_ordenes(filtro):
    return [asdict(o) for o in _gestor.buscar(filtro)]