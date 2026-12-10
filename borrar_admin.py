from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from BaseDeDatos import Base  # Asegúrate de que esta clase esté bien implementada
from PIL import Image, ImageTk
import principal_admin, consultaGrafica_admin
import mysql.connector

def confirmar_borrado():
    respuesta = messagebox.askyesno("Confirmar", "¿Estás seguro de que quieres borrar este paquete?")
    if respuesta:
        messagebox.showinfo("Éxito", "El paquete ha sido borrado correctamente.")
    else:
        messagebox.showinfo("Cancelado", "El borrado ha sido cancelado.")


def prueba(usuario_db):
    borrar = Tk()
    borrar.title("Login")
    borrar.geometry("925x500+300+200")
    borrar.resizable(False,False)
    
    def volver_a_principal():
        borrar.destroy()
        principal_admin.prueba(usuario_db)
    
    borrar.configure(bg="#001d37")
    
    Label(borrar,  text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=100,y=30)
    
    Label(borrar, text="Borrar Paquete", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350,y=20)
    
    #img = PhotoImage(file="imagenes/buscar.png")
    
    #botonBus = Button(borrar, image=img, bg="white",cursor="hand2").place(x=390,y=150)
    
    imagen_original = Image.open("imagenes/logo.jpg")  
    imagen_resized = imagen_original.resize((100, 100)) 
    img = ImageTk.PhotoImage(imagen_resized)

    # Mostrar la imagen en el Label
    Label(borrar, image=img, bg='#001d37').place(x=810, y=5)
    
    imagen_original2 = Image.open("imagenes/flecha.png")
    imagen_resized2 = imagen_original2.resize((50, 50))  
    img2 = ImageTk.PhotoImage(imagen_resized2)
    
    Button(borrar, image=img2, bg="#001d37",cursor="hand2",border=0,command=volver_a_principal).place(x=10,y=15)
    
    
    # Frame Tabla
    frame_tabla = Frame(borrar, bg="#001d37")
    frame_tabla.place(x=50, y=120, width=825, height=350)

    tabla = ttk.Treeview(frame_tabla, show="headings")
    scroll_y = ttk.Scrollbar(frame_tabla, orient="vertical", command=tabla.yview)
    scroll_x = ttk.Scrollbar(frame_tabla, orient="horizontal", command=tabla.xview)
    tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    tabla.pack(side=LEFT, fill=BOTH, expand=True)
    scroll_y.pack(side=RIGHT, fill=Y)
    scroll_x.pack(side=BOTTOM, fill=X)

    # Frame de Búsqueda
    frame_botones = Frame(borrar, bg="#001d37")
    frame_botones.place(x=450, y=70, width=400, height=40)

    Label(borrar, text="ID Paquete:", fg="white", bg="#001d37",
          font=("Microsoft YaHein UI Light", 12)).place(x=50, y=70)

    combo_id = ttk.Combobox(borrar, state="readonly", width=25, font=("Arial", 11))
    combo_id.place(x=170, y=70)

    # Conexión a la base de datos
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
            
            # Limpiar la tabla antes de cargar nuevos datos
            tabla.delete(*tabla.get_children())

            # Obtener nombres de columnas
            columnas = [desc[0] for desc in cursor.description]
            tabla["columns"] = columnas

            for col in columnas:
                tabla.heading(col, text=col)
                tabla.column(col, width=100, anchor='center')  # Ajustar el tamaño según sea necesario
            
            # Insertar datos en la tabla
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
                
    
    def eliminar_paquete():
        seleccion = tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona un paquete para eliminar.")
            return

        datos = tabla.item(seleccion[0], "values")
        id_paquete = datos[0]  

        confirmar = messagebox.askyesno("Confirmar", f"¿Eliminar el paquete con ID {id_paquete}?")
        if confirmar:
            base = Base()
            exito, mensaje = base.borrar_paquete_por_id(id_paquete)
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                tabla.delete(seleccion[0])
            else:
                messagebox.showerror("Error", mensaje)

# Asociar la función al botón de búsqueda
    Button(frame_botones, text="Buscar", bg="#ff9418", fg="white", command=buscar_paquete).pack(side=LEFT, padx=5)
    Button(frame_botones, text="Mostrar Todos", bg="#ff9418", fg="white", command=cargar_datos).pack(side=LEFT, padx=5)
    Button(frame_botones, text="Borrar", bg="#ff9418", fg="white", command=eliminar_paquete).pack(side=LEFT, padx=10)
    borrar.mainloop()
    

    
