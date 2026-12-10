from tkinter import *
from tkinter import messagebox
from BaseDeDatos import Base
from PIL import Image, ImageTk
import consulta_usuario
import Login




def prueba(usuario_db,id_usuario):
    menu = Tk()
    menu.title("Login")
    menu.geometry("925x500+300+200")
    menu.resizable(False,False)
    
    def ir_consulta():
        menu.destroy()
        consulta_usuario.prueba(usuario_db,id_usuario)
    def salir():
        menu.destroy()
        Login.Login()
        
        
    
    menu.configure(bg="#001d37")
    
    Label(menu, text=f"{usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 20, "bold")).place(x=12,y=10)
    
    Label(menu, text="Menu", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 30, "bold")).place(x=400,y=20)
    
    #img = PhotoImage(file="imagenes/buscar.png")
    
    #botonBus = Button(menu, image=img, bg="white",cursor="hand2").place(x=390,y=150)
    
    imagen_original = Image.open("imagenes/logo.jpg") 
    imagen_resized = imagen_original.resize((300, 300))  
    img = ImageTk.PhotoImage(imagen_resized)

    # Mostrar la imagen en el Label
    Label(menu, image=img, bg='#001d37').place(x=20, y=130)
    
    imagen_original2 = Image.open("imagenes/salida.png")
    imagen_resized2 = imagen_original2.resize((50, 50))  
    img2 = ImageTk.PhotoImage(imagen_resized2)
    
    Button(menu, image=img2, bg="#001d37",cursor="hand2",border=0,command=salir).place(x=850,y=15)
    
    Button(menu, width=39, pady=7, text="Consultar Paquete", bg="#fbc53e", fg="black", border=1, font=("Arial", 14, "bold"),command=ir_consulta).place(x=400,y=220)


    menu.mainloop()
    
 
