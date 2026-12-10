from tkinter import *
from tkinter import messagebox, ttk
from BaseDeDatos import Base
from PIL import Image, ImageTk
import principal_usuario


def prueba(usuario_db,id_usuario):
    consulta = Tk()
    print("Ventana creada")
    consulta.title("Consulta de Paquetes")
    consulta.geometry("925x500+300+200")
    consulta.resizable(False, False)
    consulta.configure(bg="#001d37")
    
    db = Base()
    
    def volver_a_principal():  
        consulta.destroy()
        principal_usuario.prueba(usuario_db, id_usuario)
    
    def cargar_ids():
        ids = db.obtener_ids_paquetes_por_usuario(id_usuario)
        combo_id['values'] = ids
        if ids:
            combo_id.current(0)

    
    def buscar_paquete():
        id_paquete = combo_id.get()
        
        if not id_paquete:
            messagebox.showerror("Error", "Por favor seleccione un ID de paquete")
            return
            
        paquete = db.obtener_paquete_por_id(id_paquete)
        
        if not paquete:
            messagebox.showerror("Error", "No se encontro un paquete con ese ID")
            return
            
        # Actualizar labels con la información
        lbl_nombre.config(text=paquete['nombre'])
        lbl_descripcion.config(text=paquete['descripcion'])
        lbl_direccion.config(text=paquete['direccion'])
        lbl_status.config(text=paquete['status'])
        lbl_recibido.config(text=paquete['fecha_recibido'])
        lbl_preparado.config(text=paquete['fecha_preparado'])

   
    Label(consulta, text=f"{usuario_db}", fg="#ff9418", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 14, "bold")).place(x=100, y=30)
    
    Label(consulta, text="Consulta de Paquetes", fg="#ff9418", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 30, "bold")).place(x=300, y=20)
    
    
    imagen_original = Image.open("imagenes/logo.jpg")
    imagen_resized = imagen_original.resize((100, 100))
    img = ImageTk.PhotoImage(imagen_resized)
    Label(consulta, image=img, bg='#001d37').place(x=810, y=5)
    
    
    imagen_original2 = Image.open("imagenes/salida.png")
    imagen_resized2 = imagen_original2.resize((50, 50))
    img2 = ImageTk.PhotoImage(imagen_resized2)
    Button(consulta, image=img2, bg="#001d37", cursor="hand2", 
           border=0, command=volver_a_principal).place(x=10, y=15)
    
    
    Label(consulta, text="Seleccione ID de paquete", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 15, "bold")).place(x=50, y=100)
    
    
    combo_id = ttk.Combobox(consulta, font=("Microsoft YaHei UI Light", 11))
    combo_id.place(x=50, y=150, width=200)
    
   
    Button(consulta, text="Cargar IDs", bg="#fbc53e", fg="black", 
           command=cargar_ids).place(x=260, y=148)
    
    
    Button(consulta, width=20, pady=7, text="Buscar", bg="#fbc53e", 
           fg="black", border=0, command=buscar_paquete).place(x=50, y=200)
    
    
    Label(consulta, text="Información del Paquete", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 15, "bold")).place(x=500, y=100)
    
    
    Label(consulta, text="Nombre:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=150)
    lbl_nombre = Label(consulta, text="", fg="white", bg="#001d37", 
                      font=("Microsoft YaHei UI Light", 11))
    lbl_nombre.place(x=600, y=150)
    
    Label(consulta, text="Descripción:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=180)
    lbl_descripcion = Label(consulta, text="", fg="white", bg="#001d37", 
                           font=("Microsoft YaHei UI Light", 11))
    lbl_descripcion.place(x=600, y=180)
    
    Label(consulta, text="Dirección:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=210)
    lbl_direccion = Label(consulta, text="", fg="white", bg="#001d37", 
                         font=("Microsoft YaHei UI Light", 11))
    lbl_direccion.place(x=600, y=210)
    
    Label(consulta, text="Estado:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=240)
    lbl_status = Label(consulta, text="", fg="white", bg="#001d37", 
                      font=("Microsoft YaHei UI Light", 11))
    lbl_status.place(x=600, y=240)
    
    Label(consulta, text="Fecha Recibido:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=270)
    lbl_recibido = Label(consulta, text="", fg="white", bg="#001d37", 
                        font=("Microsoft YaHei UI Light", 11))
    lbl_recibido.place(x=600, y=270)
    
    Label(consulta, text="Fecha Preparado:", fg="white", bg="#001d37", 
          font=("Microsoft YaHei UI Light", 11, "bold")).place(x=500, y=300)
    lbl_preparado = Label(consulta, text="", fg="white", bg="#001d37", 
                         font=("Microsoft YaHei UI Light", 11))
    lbl_preparado.place(x=600, y=300)
    
    #cargar IDs al iniciar
    cargar_ids()
    
    consulta.mainloop()