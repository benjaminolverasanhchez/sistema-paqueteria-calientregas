from tkinter import *
from tkinter import messagebox
from BaseDeDatos import Base
from PIL import Image, ImageTk
import consulta_admin
import agregar_admin
import borrar_admin
import modificar_admin
import Login
import agrega_usuarios


def prueba(usuario_db):
    
    db = Base()
    
    menu = Tk()
    menu.title("principal")
    menu.geometry("925x500+300+200")
    menu.resizable(False,False)
    
    def ir_consulta():
        menu.destroy()
        consulta_admin.prueba(usuario_db)
    def ir_agregar():
        menu.destroy()
        agregar_admin.prueba(usuario_db)
        
    def ir_borrar():
        menu.destroy()
        borrar_admin.prueba(usuario_db)
        
    def ir_modificar():
        menu.destroy()
        modificar_admin.prueba(usuario_db)
        
    def salir():
        menu.destroy()
        Login.Login()
        
    def usuarios():
        menu.destroy()
        agrega_usuarios.prueba(usuario_db)
        
    
    menu.configure(bg="#001d37")
    
    Label(menu, text=f"{usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 20, "bold")).place(x=12,y=10)
    
    Label(menu, text="Menu", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 30, "bold")).place(x=400,y=20)
    
    #img = PhotoImage(file="imagenes/buscar.png")
    
    #botonBus = Button(menu, image=img, bg="white",cursor="hand2").place(x=390,y=150)
    
    imagen_original = Image.open("imagenes/logo.jpg")  
    imagen_resized = imagen_original.resize((300, 300))  
    img = ImageTk.PhotoImage(imagen_resized)

    # Mostrar la imagen en el Label
    Label(menu, image=img, bg='#001d37').place(x=100, y=130)
    
    imagen_original2 = Image.open("imagenes/salida.png")
    imagen_resized2 = imagen_original2.resize((50, 50))  
    img2 = ImageTk.PhotoImage(imagen_resized2)
    
    imagen_original3 = Image.open("imagenes/agr.png")
    imagen_resized3 = imagen_original3.resize((50, 50))  
    img3 = ImageTk.PhotoImage(imagen_resized3)
    
    Button(menu, image=img3, bg="#001d37",cursor="hand2",border=0,command=usuarios).place(x=30, y=420)
    
    Button(menu, image=img2, bg="#001d37",cursor="hand2",border=0,command=salir).place(x=850,y=15)
    
    Button(menu, width=39, pady=7, text="Agregar Paquete", bg="#fbc53e", fg="black", border=1,command=ir_agregar).place(x=500,y=150)
    
    Button(menu, width=39, pady=7, text="Borrar Paquete", bg="#fbc53e", fg="black", border=1,command=ir_borrar).place(x=500,y=220)
    
    Button(menu, width=39, pady=7, text="Modificar Paquete", bg="#fbc53e", fg="black", border=1,command=ir_modificar).place(x=500,y=290)
    
    Button(menu, width=39, pady=7, text="Consultar Paquete", bg="#fbc53e", fg="black", border=1,command=ir_consulta).place(x=500,y=360)


    menu.mainloop()
    

    
