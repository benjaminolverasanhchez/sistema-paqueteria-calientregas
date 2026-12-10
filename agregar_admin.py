from tkinter import *
from tkinter import messagebox
from BaseDeDatos import Base
from PIL import Image, ImageTk
from tkinter.ttk import Combobox
from tkcalendar import DateEntry
import principal_admin


def prueba(usuario_db):
    agregar = Tk()
    agregar.title("Login")
    agregar.geometry("925x500+300+200")
    agregar.resizable(False,False)
        
    def volver_a_principal():
        agregar.destroy()
        principal_admin.prueba(usuario_db)
    
    def insertar_paquete():
        nombre = nombre_admin.get("1.0", "end").strip()
        descripcion = descripcion_admin.get("1.0", "end").strip()
        direccion = dirrecion_admin.get("1.0", "end").strip()
        status = estatus_admin.get()
        recibido = fecha_recibido_admin.get_date()
        preparado = fecha_preparado_admin.get_date()
        id_cliente = id_cliente_admin.get().strip()  


        if not nombre or not descripcion or not direccion or not status or not id_cliente:
            messagebox.showerror("Error", "Por favor completa todos los campos obligatorios.")
            return

        bd = Base()
        exito, mensaje = bd.insertar_paquete(nombre, descripcion, status, recibido, preparado, id_cliente, direccion)
        
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            limpiar_campos()
        else:
            messagebox.showerror("Error", mensaje)

    def limpiar_campos():
        # Limpiar campos de texto
        nombre_admin.delete("1.0", END)
        descripcion_admin.delete("1.0", END)
        dirrecion_admin.delete("1.0", END)
        
        # Resetear Comboboxes
        id_cliente_admin.set('')
        estatus_admin.set('')
        
        
        fecha_recibido_admin.set_date(None)
        fecha_preparado_admin.set_date(None)

    
    agregar.configure(bg="#001d37")
    
    bd = Base()
    
    Label(agregar,  text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=100,y=30)
    
    Label(agregar, text="Agregar Paquete", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350,y=20)
    
    #img = PhotoImage(file="imagenes/buscar.png")
    
    #botonBus = Button(agregar, image=img, bg="white",cursor="hand2").place(x=390,y=150)
    
    imagen_original = Image.open("imagenes/logo.jpg")  
    imagen_resized = imagen_original.resize((100, 100))  
    img = ImageTk.PhotoImage(imagen_resized)

    # Mostrar la imagen en el Label
    Label(agregar, image=img, bg='#001d37').place(x=810, y=5)
    
    imagen_original2 = Image.open("imagenes/flecha.png")
    imagen_resized2 = imagen_original2.resize((50, 50))  
    img2 = ImageTk.PhotoImage(imagen_resized2)
    
    Button(agregar, image=img2, bg="#001d37",cursor="hand2",border=0,command=volver_a_principal).place(x=10,y=15)
    
    Label(agregar, text="Id Paquete",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=50,y=150)
    siguiente_id = bd.siguente_id_paquete()
    id = Text(agregar, width=30, height=1, fg="black", border=1, bg="white", font=("Microsoft YaHei UI Light", 11))
    id.place(x=50,y=180)
    id.insert("1.0", str(siguiente_id))
    id.config(state="disabled")

    
    Label(agregar, text="Nombre",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=50,y=210)
    nombre_admin = Text(agregar, width=30, height=1, fg="black", border=1, bg="white", font=("Microsoft YaHei UI Light", 11))
    nombre_admin.place(x=50,y=240)
    
    Label(agregar, text="Descripcion",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=50,y=270)
    descripcion_admin = Text(agregar, width=30, height=1, fg="black", border=1, bg="white", font=("Microsoft YaHei UI Light", 11))
    descripcion_admin.place(x=50,y=300)
    
    Label(agregar, text="Direccion",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=50,y=330)
    dirrecion_admin = Text(agregar, width=30, height=1, fg="black", border=1, bg="white", font=("Microsoft YaHei UI Light", 11))
    dirrecion_admin.place(x=50,y=360)
    
    
    Label(agregar, text="Id cliente",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=400,y=150)
    ids_clientes = bd.obtener_ids_clientes()
    id_cliente_admin = Combobox(agregar, values=ids_clientes, state="readonly")
    id_cliente_admin.place(x=400, y=180)
    
    Label(agregar, text="Estatus",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=400,y=210)
    opciones = ["En camino", "En bodega", "Entregado"]
    estatus_admin = Combobox(agregar, values=opciones, state="readonly")
    estatus_admin.place(x=400,y=240)
    
    Label(agregar, text="Fecha de Recibido",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=400,y=270)
    fecha_recibido_admin = DateEntry(agregar, width=12, background="darkblue", foreground="white", borderwidth=2)
    fecha_recibido_admin.place(x=400,y=300)
    
    Label(agregar, text="Fecha de Preparado",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=400,y=330)
    fecha_preparado_admin = DateEntry(agregar, width=12, background="darkblue", foreground="white", borderwidth=2)
    fecha_preparado_admin.place(x=400,y=350)
    
    Button(agregar, width=30, pady=10, text="Agregar", bg="#fbc53e", fg="black", border=0,command=insertar_paquete).place(x=650,y=250)
    
    
    
    
    
    


    agregar.mainloop()
    
    
