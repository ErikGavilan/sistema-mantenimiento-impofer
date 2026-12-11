import customtkinter as ctk
from tkinter import messagebox
from backend import EstadoOrden, GestorOrdenes


def obtener_id_seleccionado(caja_texto):
    seleccion = caja_texto.get("insert", "insert lineend")
    if not seleccion.strip():
        return None
    id_text = seleccion.split("|")[0].strip()
    return int(id_text.split(":")[1])


class AppOrdenes:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Órdenes de Trabajo")
        self.ventana.geometry("1200x700")
        self.gestor = GestorOrdenes()

        self._crear_panel_registro()
        self._crear_panel_lista()
        self._crear_panel_estado()
        self._crear_panel_busqueda()
        self.actualizar_lista_gui()

    def _crear_panel_registro(self):
        frame_registro = ctk.CTkFrame(master=self.ventana)
        frame_registro.pack(padx=20, pady=10, fill="x")

        label_titulo = ctk.CTkLabel(
            frame_registro, text="Registrar Nueva Orden", font=("Arial", 20)
        )
        label_titulo.grid(row=0, column=0, columnspan=2, pady=10)

        self.entry_cliente = ctk.CTkEntry(
            frame_registro, placeholder_text="Nombre del Cliente", width=400
        )
        self.entry_cliente.grid(row=1, column=0, padx=10, pady=5)

        self.entry_equipo = ctk.CTkEntry(
            frame_registro, placeholder_text="Equipo", width=400
        )
        self.entry_equipo.grid(row=2, column=0, padx=10, pady=5)

        self.entry_descripcion = ctk.CTkEntry(
            frame_registro, placeholder_text="Descripción del Problema", width=400
        )
        self.entry_descripcion.grid(row=3, column=0, padx=10, pady=5)

        btn_crear = ctk.CTkButton(
            frame_registro, text="Crear Orden", command=self.crear_orden_gui, width=200
        )
        btn_crear.grid(row=4, column=0, padx=10, pady=10)

    def _crear_panel_lista(self):
        frame_lista = ctk.CTkFrame(master=self.ventana)
        frame_lista.pack(padx=20, pady=10, fill="both", expand=True)

        self.lista_ordenes = ctk.CTkTextbox(frame_lista, width=1100, height=300)
        self.lista_ordenes.pack(padx=10, pady=10, fill="both", expand=True)

    def _crear_panel_estado(self):
        frame_estado = ctk.CTkFrame(master=self.ventana)
        frame_estado.pack(padx=20, pady=10, fill="x")

        opciones_estado = [estado.value for estado in EstadoOrden]
        self.estado_var = ctk.StringVar(value=opciones_estado[0])

        dropdown_estado = ctk.CTkOptionMenu(
            frame_estado, values=opciones_estado, variable=self.estado_var
        )
        dropdown_estado.grid(row=0, column=0, padx=10, pady=10)

        btn_actualizar_estado = ctk.CTkButton(
            frame_estado, text="Actualizar Estado", command=self.actualizar_estado_gui
        )
        btn_actualizar_estado.grid(row=0, column=1, padx=10, pady=10)

    def _crear_panel_busqueda(self):
        frame_busqueda = ctk.CTkFrame(master=self.ventana)
        frame_busqueda.pack(padx=20, pady=10, fill="x")

        self.entry_busqueda = ctk.CTkEntry(
            frame_busqueda, placeholder_text="Buscar por nombre o serial", width=400
        )
        self.entry_busqueda.grid(row=0, column=0, padx=10, pady=10)

        btn_buscar = ctk.CTkButton(
            frame_busqueda, text="Buscar", command=self.buscar_orden_gui
        )
        btn_buscar.grid(row=0, column=1, padx=10, pady=10)

        btn_eliminar = ctk.CTkButton(
            frame_busqueda,
            text="Eliminar Orden Seleccionada",
            command=self.eliminar_orden_gui,
            fg_color="red",
        )
        btn_eliminar.grid(row=0, column=2, padx=10, pady=10)

    def crear_orden_gui(self):
        cliente = self.entry_cliente.get()
        equipo = self.entry_equipo.get()
        descripcion = self.entry_descripcion.get()

        if not cliente or not equipo or not descripcion:
            messagebox.showerror("Error", "Debe completar todos los campos.")
            return

        self.gestor.crear(cliente, equipo, descripcion)

        self.entry_cliente.delete(0, ctk.END)
        self.entry_equipo.delete(0, ctk.END)
        self.entry_descripcion.delete(0, ctk.END)

        self.actualizar_lista_gui()
        messagebox.showinfo("Éxito", "Orden creada exitosamente.")

    def actualizar_lista_gui(self, ordenes=None):
        self.lista_ordenes.delete("1.0", ctk.END)
        if ordenes is None:
            ordenes = self.gestor.listar()
        for orden in ordenes:
            self.lista_ordenes.insert(ctk.END, orden.resumen() + "\n")

    def actualizar_estado_gui(self):
        id_orden = obtener_id_seleccionado(self.lista_ordenes)
        if id_orden is None:
            messagebox.showerror("Error", "Seleccione una orden para actualizar.")
            return

        nuevo_estado = self.estado_var.get()
        self.gestor.actualizar_estado(id_orden, nuevo_estado)
        self.actualizar_lista_gui()
        messagebox.showinfo("Éxito", "Estado actualizado correctamente.")

    def eliminar_orden_gui(self):
        id_orden = obtener_id_seleccionado(self.lista_ordenes)
        if id_orden is None:
            messagebox.showerror("Error", "Seleccione una orden para eliminar.")
            return

        if not messagebox.askyesno(
            "Confirmar", f"¿Seguro que desea eliminar la orden con ID {id_orden}?"
        ):
            return

        self.gestor.eliminar(id_orden)
        self.actualizar_lista_gui()
        messagebox.showinfo("Éxito", "Orden eliminada correctamente.")

    def buscar_orden_gui(self):
        filtro = self.entry_busqueda.get()
        resultados = self.gestor.buscar(filtro)
        if resultados:
            self.actualizar_lista_gui(resultados)
        else:
            messagebox.showinfo(
                "Sin resultados", "No se encontraron órdenes con ese filtro."
            )


def iniciar_gui():
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    ventana = ctk.CTk()
    AppOrdenes(ventana)
    ventana.mainloop()