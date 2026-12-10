from tkinter import *
from tkinter import messagebox
from BaseDeDatos import Base
from PIL import Image, ImageTk
from tkinter.ttk import Combobox
from tkcalendar import DateEntry
from tkinter.ttk import Combobox
import principal_admin


def prueba(usuario_db):
    usuarios = Tk()
    usuarios.title("Login")
    usuarios.geometry("925x500+300+200")
    usuarios.resizable(False,False)
    
    def volver_a_principal():
        usuarios.destroy()
        principal_admin.prueba(usuario_db)
        
    def agregar_usuario():
        nombre = usuario.get()
        contrasena = contra.get()
        rol = combo.get()

        if not nombre or not contrasena or not rol:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return

        exito, mensaje = bd.insertar_usuario(nombre, contrasena, rol)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            usuario.delete(0, END)
            contra.delete(0, END)
            combo.set("")
        else:
            messagebox.showerror("Error", mensaje)


    
    usuarios.configure(bg="#001d37")
    
    bd = Base()
    
    Label(usuarios,  text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=100,y=30)
    
    Label(usuarios, text="usuarios Paquete", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350,y=20)
    
    
    imagen_original3 = Image.open("imagenes/logo.jpg")  
    imagen_resized3 = imagen_original3.resize((300, 300))  
    img3 = ImageTk.PhotoImage(imagen_resized3)

    # Mostrar la imagen en el Label
    Label(usuarios, image=img3, bg='#001d37').place(x=100, y=130)
    
    imagen_original = Image.open("imagenes/logo.jpg")  
    imagen_resized = imagen_original.resize((100, 100))  
    img = ImageTk.PhotoImage(imagen_resized)

    # Mostrar la imagen en el Label
    Label(usuarios, image=img, bg='#001d37').place(x=810, y=5)
    
    imagen_original2 = Image.open("imagenes/flecha.png")
    imagen_resized2 = imagen_original2.resize((50, 50))  
    img2 = ImageTk.PhotoImage(imagen_resized2)
    
    Button(usuarios, image=img2, bg="#001d37",cursor="hand2",border=0,command=volver_a_principal).place(x=10,y=15)
    
    Label(usuarios, text="Usuario",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=500,y=150)
    usuario = usuario = Entry(usuarios, width=30, font=("Microsoft YaHei UI Light", 11))
    usuario.place(x=500,y=175)
    
    Label(usuarios, text="Contrsaeña",fg="white", bg="#001d37", font=("Microsoft YaHein UI Light", 11, "bold")).place(x=500,y=210)
    contra = Entry(usuarios, width=30, show="*", font=("Microsoft YaHei UI Light", 11))
    contra.place(x=500,y=235)
    
    valores = ["admin", "usuario"]
    combo = Combobox(usuarios, values=valores, state="readonly")
    combo.set("usuario")
    combo.place(x=500, y=280)
    
    Button(usuarios, width=39, pady=7, text="Agregar", bg="#fbc53e", fg="black", border=1,command=agregar_usuario).place(x=500,y=330)

    
    
    
    
    
    


    usuarios.mainloop()
    
