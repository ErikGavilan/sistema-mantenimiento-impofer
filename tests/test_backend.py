import importlib
import unittest

import backend


class TestBackend(unittest.TestCase):

    def setUp(self):
        importlib.reload(backend)

    def test_crear_orden_asigna_id_serial_y_estado_inicial(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        orden = backend.listar_ordenes()[0]
        self.assertEqual(orden["id"], 1)
        self.assertEqual(orden["serial"], "00001")
        self.assertEqual(orden["cliente"], "Ana")
        self.assertEqual(orden["estado"], "Por revisión")
        self.assertNotEqual(orden["fecha_ingreso"], "")

    def test_ids_y_seriales_son_consecutivos(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.crear_orden("Luis", "Bomba", "Hace ruido")
        ordenes = backend.listar_ordenes()
        self.assertEqual([o["id"] for o in ordenes], [1, 2])
        self.assertEqual([o["serial"] for o in ordenes], ["00001", "00002"])

    def test_no_repite_id_despues_de_eliminar(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.crear_orden("Luis", "Bomba", "Hace ruido")
        backend.eliminar_orden(1)
        backend.crear_orden("Marta", "Motor", "Se calienta")
        ids = [o["id"] for o in backend.listar_ordenes()]
        self.assertEqual(ids, [2, 3])

    def test_cotizacion_registra_fecha(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.actualizar_orden(1, "Cotización enviada")
        orden = backend.listar_ordenes()[0]
        self.assertEqual(orden["estado"], "Cotización enviada")
        self.assertNotEqual(orden["fecha_cotizacion"], "")

    def test_finalizar_calcula_duracion(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.actualizar_orden(1, "Ejecutando mantenimiento")
        backend.actualizar_orden(1, "Finalizado")
        orden = backend.listar_ordenes()[0]
        self.assertNotEqual(orden["fecha_entrega"], "")
        self.assertEqual(orden["duracion_mantenimiento"], 0)  # mismo día

    def test_actualizar_orden_inexistente_devuelve_false(self):
        self.assertFalse(backend.actualizar_orden(99, "Finalizado"))

    def test_buscar_por_cliente_sin_importar_mayusculas(self):
        backend.crear_orden("Ana Pérez", "Compresor", "No enciende")
        backend.crear_orden("Luis", "Bomba", "Hace ruido")
        resultado = backend.buscar_ordenes("  ana ")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["cliente"], "Ana Pérez")

    def test_buscar_por_serial(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.crear_orden("Luis", "Bomba", "Hace ruido")
        resultado = backend.buscar_ordenes("00002")
        self.assertEqual(resultado[0]["cliente"], "Luis")

    def test_buscar_con_filtro_vacio_devuelve_todas(self):
        backend.crear_orden("Ana", "Compresor", "No enciende")
        backend.crear_orden("Luis", "Bomba", "Hace ruido")
        self.assertEqual(len(backend.buscar_ordenes("   ")), 2)


if __name__ == "__main__":
    unittest.main()