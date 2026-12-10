from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from BaseDeDatos import Base
from PIL import Image, ImageTk
import principal_admin, consultaGrafica_admin
import mysql.connector

def prueba(usuario_db):
    modificar = Tk()
    modificar.title("Consulta")
    modificar.geometry("925x550+300+200")
    modificar.resizable(False, False)
    modificar.configure(bg="#001d37")

    def volver_a_principal():
        modificar.destroy()
        modificar.quit()
        principal_admin.prueba(usuario_db)

    modificar.protocol("WM_DELETE_WINDOW", volver_a_principal)

    # Header
    Label(modificar, text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37",
          font=("Microsoft YaHein UI Light", 14, "bold")).place(x=120, y=25)
    
    Label(modificar, text="Consulta Paquete", fg="#ff9418", bg="#001d37",
          font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350, y=20)

    # Logo
    imagen_original = Image.open("imagenes/logo.jpg")
    img = ImageTk.PhotoImage(imagen_original.resize((100, 100)))
    Label(modificar, image=img, bg="#001d37").place(x=810, y=5)

    # Botón volver
    imagen_original2 = Image.open("imagenes/flecha.png")
    img2 = ImageTk.PhotoImage(imagen_original2.resize((50, 50)))
    Button(modificar, image=img2, bg="#001d37", border=0, cursor="hand2", command=volver_a_principal).place(x=10, y=15)

    # Búsqueda
    Label(modificar, text="ID Paquete:", fg="white", bg="#001d37",
          font=("Microsoft YaHein UI Light", 14)).place(x=50, y=140)

    combo_id = ttk.Combobox(modificar, state="readonly", width=25, font=("Arial", 11))
    combo_id.place(x=170, y=140)

    # Frame botones
    frame_botones = Frame(modificar, bg="#001d37")
    frame_botones.place(x=450, y=130, width=400, height=40)

    # Tabla
    frame_tabla = Frame(modificar, bg="#001d37")
    frame_tabla.place(x=50, y=190, width=825, height=330)

    tabla = ttk.Treeview(frame_tabla, show="headings")
    scroll_y = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
    scroll_x = ttk.Scrollbar(frame_tabla, orient="horizontal", command=tabla.xview)
    tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    tabla.pack(side=LEFT, fill=BOTH, expand=True)
    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)

    # Conexión BD
    base_datos = Base()
    combo_id["values"] = base_datos.obtener_ids_paquetes()
    combo_id.set("Seleccione un ID")

    def cargar_datos():
        conexion = base_datos.conectar()
        if not conexion:
            messagebox.showerror("Error", "No se pudo conectar a la base de datos.")
            return
        
        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM paquetes")
            tabla.delete(*tabla.get_children())
            columnas = [desc[0] for desc in cursor.description]
            tabla["columns"] = columnas
            for col in columnas:
                tabla.heading(col, text=col)
                tabla.column(col, width=100, anchor='center')
            for fila in cursor:
                tabla.insert("", "end", values=tuple(fila.values()))
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error al cargar datos: {err}")
        finally:
            if conexion.is_connected():
                cursor.close()
                conexion.close()

    def buscar_paquete():
        id_seleccionado = combo_id.get()
        if not id_seleccionado or id_seleccionado == "Seleccione un ID":
            messagebox.showwarning("Advertencia", "Seleccione un ID de paquete.")
            return
        try:
            paquete = base_datos.obtener_paquete_por_id(id_seleccionado)
            if paquete:
                tabla.delete(*tabla.get_children())
                columnas = list(paquete.keys())
                tabla["columns"] = columnas
                for col in columnas:
                    tabla.heading(col, text=col)
                    tabla.column(col, width=100, anchor='center')
                valores = tuple(paquete[col] for col in columnas)
                tabla.insert("", "end", values=valores)
            else:
                messagebox.showinfo("Sin resultados", "No se encontró el paquete con ese ID.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    def go_toGrafica():
        modificar.destroy()
        consultaGrafica_admin.prueba(usuario_db)

    # Botones
    Button(frame_botones, text="Buscar", bg="#ff9418", fg="white", font=("Arial", 10, "bold"),
           width=12, command=buscar_paquete).pack(side=LEFT, padx=5)

    Button(frame_botones, text="Mostrar Todos", bg="#ff9418", fg="white", font=("Arial", 10, "bold"),
           width=12, command=cargar_datos).pack(side=LEFT, padx=5)

    Button(frame_botones, text="Gráfica", bg="#ff9418", fg="white", font=("Arial", 10, "bold"),
           width=12, command=go_toGrafica).pack(side=LEFT, padx=5)

    modificar.mainloop()
