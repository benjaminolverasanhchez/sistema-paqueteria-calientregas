from tkinter import *
from BaseDeDatos import Base
import principal_usuario
import principal_admin
import sys



db = Base() 

def Login():
    login = Tk()
    login.title("Login")
    login.geometry("925x500+300+200")
    login.resizable(False,False)

    login.configure(bg="white")

    def IniciarSesion():
        user = usuario.get()
        contrasena = contra.get()
        
        # Validar usuario y contraseña en la base de datos
        resultado_usuario = db.validar_usuario(user, contrasena)
        
        if resultado_usuario:
            id_usuario = resultado_usuario["ID_usuario"]
            usuario_db = resultado_usuario["nombre"]
            contrasena_db = resultado_usuario["contraseña"]
            rol = resultado_usuario["rol"]

            resultado.config(text="¡Sesión Iniciada!", fg="green")  
            print(f"Usuario: {usuario_db}, Rol: {rol}")  # Aquí se imprimirá el rol
            
            
            login.destroy()
            
            if rol == "admin":
                principal_admin.prueba(usuario_db)
            else:
                principal_usuario.prueba(usuario_db,id_usuario)
        else:
            resultado.config(text="¡Algo está mal!", fg="red")  

    img = PhotoImage(file=("imagenes/paqueteria.png"))
    Label(login, image=img, bg='white').place(x=50,y=50)

    datos = Frame(login, width=350, height=350, bg="white")
    datos.place(x=480,y=70)

    encabezado = Label(datos, text="Iniciar Sesion", fg="#57a1f1", bg="white", font=("Microsoft YaHein UI Light", 23, "bold"))
    encabezado.place(x=100, y=5)

    #-----------------------------------------------------------

    Label(datos, text="Usuario", fg="#57a1f1", bg="white", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=30, y=50)
    usuario = Entry(datos, width=25, fg="black", border=2, bg="white", font=("Microsoft YaHein UI Light", 11))
    usuario.place(x=30, y=80)

    Label(datos, text="Contraseña", fg="#57a1f1", bg="white", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=30, y=120)
    contra = Entry(datos, width=25, fg="black", border=2, bg="white", font=("Microsoft YaHein UI Light", 11), show="*")
    contra.place(x=30, y=150)

    #--------------------------------------------------------------

    Button(datos, width=39, pady=7, text="Entrar", bg="#57a1f8", fg="white", border=0, command=IniciarSesion).place(x=35,y=204)
    resultado = Label(datos, text="", fg="black", bg="white", font=("Microsoft YaHein UI Light", 12, "bold"))
    resultado.place(x=30, y=240)

    Label(login, text="CALI - ENTREGAS", fg="#57a1f1", bg="white", font=("Microsoft YaHein UI Light", 23, "bold")).place(x=100,y=410)


    login.mainloop()

if __name__ == "__main__":
    Login()