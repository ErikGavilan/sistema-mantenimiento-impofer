import unittest

from backend import EstadoOrden, GestorOrdenes


class TestGestorOrdenes(unittest.TestCase):

    def setUp(self):
        self.gestor = GestorOrdenes()

    def test_crear_orden_asigna_id_serial_y_estado_inicial(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        orden = self.gestor.listar()[0]
        self.assertEqual(orden.id, 1)
        self.assertEqual(orden.serial, "00001")
        self.assertEqual(orden.cliente, "Ana")
        self.assertEqual(orden.estado, EstadoOrden.POR_REVISION.value)
        self.assertNotEqual(orden.fecha_ingreso, "")

    def test_ids_y_seriales_son_consecutivos(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.crear("Luis", "Bomba", "Hace ruido")
        ordenes = self.gestor.listar()
        self.assertEqual([o.id for o in ordenes], [1, 2])
        self.assertEqual([o.serial for o in ordenes], ["00001", "00002"])

    def test_no_repite_id_despues_de_eliminar(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.crear("Luis", "Bomba", "Hace ruido")
        self.gestor.eliminar(1)
        self.gestor.crear("Marta", "Motor", "Se calienta")
        self.assertEqual([o.id for o in self.gestor.listar()], [2, 3])

    def test_cotizacion_registra_fecha(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.actualizar_estado(1, EstadoOrden.COTIZACION_ENVIADA.value)
        orden = self.gestor.obtener(1)
        self.assertEqual(orden.estado, EstadoOrden.COTIZACION_ENVIADA.value)
        self.assertNotEqual(orden.fecha_cotizacion, "")

    def test_finalizar_calcula_duracion(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.actualizar_estado(1, EstadoOrden.EJECUTANDO.value)
        self.gestor.actualizar_estado(1, EstadoOrden.FINALIZADO.value)
        orden = self.gestor.obtener(1)
        self.assertNotEqual(orden.fecha_entrega, "")
        self.assertEqual(orden.duracion_mantenimiento, 0)  # mismo día

    def test_actualizar_orden_inexistente_devuelve_false(self):
        self.assertFalse(self.gestor.actualizar_estado(99, EstadoOrden.FINALIZADO.value))

    def test_buscar_por_cliente_sin_importar_mayusculas(self):
        self.gestor.crear("Ana Pérez", "Compresor", "No enciende")
        self.gestor.crear("Luis", "Bomba", "Hace ruido")
        resultado = self.gestor.buscar("  ana ")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0].cliente, "Ana Pérez")

    def test_buscar_por_serial(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.crear("Luis", "Bomba", "Hace ruido")
        self.assertEqual(self.gestor.buscar("00002")[0].cliente, "Luis")

    def test_buscar_con_filtro_vacio_devuelve_todas(self):
        self.gestor.crear("Ana", "Compresor", "No enciende")
        self.gestor.crear("Luis", "Bomba", "Hace ruido")
        self.assertEqual(len(self.gestor.buscar("   ")), 2)

    def test_resumen_muestra_los_datos_de_la_orden(self):
        orden = self.gestor.crear("Ana", "Compresor", "No enciende")
        texto = orden.resumen()
        self.assertTrue(texto.startswith("ID: 1 | Serial: 00001"))
        self.assertIn("Cliente: Ana", texto)


if __name__ == "__main__":
    unittest.main()
