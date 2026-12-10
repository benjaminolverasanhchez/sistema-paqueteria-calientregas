from tkinter import *
from tkinter import messagebox
from BaseDeDatos import Base
from PIL import Image, ImageTk
from tkinter.ttk import Combobox
import principal_admin

def prueba(usuario_db):
    modificar = Tk()
    modificar.title("Modificar Paquete")
    modificar.geometry("925x500+300+200")
    modificar.resizable(False, False)
    modificar.configure(bg="#001d37")

    base_datos = Base()

    def volver_a_principal():
        modificar.destroy()
        principal_admin.prueba(usuario_db)

    Label(modificar, text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=100,y=30)
    Label(modificar, text="Modificar Paquete", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350,y=20)

    # Logo e imagen
    logo = ImageTk.PhotoImage(Image.open("imagenes/logo.jpg").resize((100, 100)))
    Label(modificar, image=logo, bg='#001d37').place(x=810, y=5)
    flecha = ImageTk.PhotoImage(Image.open("imagenes/flecha.png").resize((50, 50)))
    Button(modificar, image=flecha, bg="#001d37", cursor="hand2", border=0, command=volver_a_principal).place(x=10,y=15)

    # Combo de ID paquete
    Label(modificar, text="ID Paquete", fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 16, "bold")).place(x=50,y=150)
    combo_id = Combobox(modificar, state="readonly")
    combo_id.place(x=50, y=200)

    # Cargar IDs de paquetes en el ComboBox
    combo_id["values"] = base_datos.obtener_ids_paquetes()

    # Campos de datos
    Label(modificar, text="Nombre del paquete", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350,y=150)
    nombre_txt = Text(modificar, width=30, height=1)
    nombre_txt.place(x=350, y=175)

    Label(modificar, text="Descripción", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350,y=200)
    descripcion_txt = Text(modificar, width=30, height=1)
    descripcion_txt.place(x=350, y=225)

    Label(modificar, text="Dirección", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350, y=250)
    direccion_txt = Text(modificar, width=30, height=1)
    direccion_txt.place(x=350, y=275)

    Label(modificar, text="Status", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350, y=300)
    opciones = ["En camino", "En bodega", "Entregado"]
    status_txt = Combobox(modificar, values=opciones, state="readonly")
    status_txt.place(x=350, y=325)
    

    Label(modificar, text="Fecha Recibido", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350, y=350)
    fecha_recibido_txt = Text(modificar, width=30, height=1)
    fecha_recibido_txt.place(x=350, y=375)

    Label(modificar, text="Fecha Preparado", fg="white", bg="#001d37", font=("Microsoft YaHei UI Light", 11, "bold")).place(x=350, y=400)
    fecha_preparado_txt = Text(modificar, width=30, height=1)
    fecha_preparado_txt.place(x=350, y=425)

    def mostrar_datos():
        id_paquete = combo_id.get()
        if not id_paquete:
            messagebox.showwarning("Advertencia", "Seleccione un ID de paquete.")
            return

        datos = base_datos.obtener_paquete_por_id(id_paquete)
        if datos:
            nombre_txt.delete("1.0", END)
            nombre_txt.insert(END, datos["nombre"])

            descripcion_txt.delete("1.0", END)
            descripcion_txt.insert(END, datos["descripcion"])

            direccion_txt.delete("1.0", END)
            direccion_txt.insert(END, datos["direccion"])

            
            status_txt.set(datos["status"])

            fecha_recibido_txt.delete("1.0", END)
            fecha_recibido_txt.insert(END, str(datos["fecha_recibido"]))

            fecha_preparado_txt.delete("1.0", END)
            fecha_preparado_txt.insert(END, str(datos["fecha_preparado"]))
        else:
            messagebox.showinfo("No encontrado", "No se encontró el paquete.")

    def modificar_paquete():
        id_paquete = combo_id.get()
        if not id_paquete:
            messagebox.showwarning("Advertencia", "Seleccione un ID de paquete.")
            return
        
        if not nombre_txt.get("1.0", "end-1c").strip() or not descripcion_txt.get("1.0", "end-1c").strip() or not direccion_txt.get("1.0", "end-1c").strip() or not status_txt.get():
            messagebox.showerror("Error", "Por favor, completa todos los campos obligatorios.")
            return

        nombre = nombre_txt.get("1.0", END).strip()
        descripcion = descripcion_txt.get("1.0", END).strip()
        direccion = direccion_txt.get("1.0", END).strip()
        status = status_txt.get()
        fecha_recibido = fecha_recibido_txt.get("1.0", END).strip()
        fecha_preparado = fecha_preparado_txt.get("1.0", END).strip()

        try:
            base_datos.actualizar_paquete(id_paquete, nombre, descripcion, direccion, status, fecha_recibido, fecha_preparado)
            messagebox.showinfo("Éxito", "Paquete modificado correctamente.")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo actualizar: {e}")

    Button(modificar, width=25, pady=7, text="Mostrar", bg="#fbc53e", fg="black", border=0, command=mostrar_datos).place(x=50, y=250)
    Button(modificar, width=25, pady=10, text="Modificar", bg="#fbc53e", fg="black", border=0, command=modificar_paquete).place(x=650, y=250)

    modificar.mainloop()
