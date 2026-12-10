from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from PIL import Image, ImageTk
from BaseDeDatos import Base
import consulta_admin
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
matplotlib.use('TkAgg') 
import matplotlib.pyplot as plt



def prueba(usuario_db):
    modificar = Tk()
    modificar.title("Consulta")
    modificar.geometry("925x500+300+200")
    modificar.resizable(False, False)
    modificar.configure(bg="#001d37")

    def volver_a_principal():
        modificar.destroy()
        consulta_admin.prueba(usuario_db)

    Label(modificar, text=f"Usuario: {usuario_db}", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 14, "bold")).place(x=100, y=30)
    Label(modificar, text="Consulta Paquete", fg="#ff9418", bg="#001d37", font=("Microsoft YaHein UI Light", 25, "bold")).place(x=350, y=20)

    imagen_original = Image.open("imagenes/logo.jpg").resize((100, 100))
    modificar.img = ImageTk.PhotoImage(imagen_original)
    Label(modificar, image=modificar.img, bg='#001d37').place(x=810, y=5)

    imagen_original2 = Image.open("imagenes/flecha.png").resize((50, 50))
    modificar.img2 = ImageTk.PhotoImage(imagen_original2)
    Button(modificar, image=modificar.img2, bg="#001d37", cursor="hand2", border=0, command=volver_a_principal).place(x=10, y=15)

    # Frame de búsqueda
    frame_busqueda = Frame(modificar, bg="#001d37")
    frame_busqueda.place(x=50, y=120)

    frame_grafica = Frame(modificar, bg="#001d37")
    frame_grafica.place(x=300, y=200, width=600, height=280)


    Label(frame_busqueda, text="Fecha de inicio:", fg="white", bg="#001d37").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    cal_inicio = DateEntry(frame_busqueda, width=12, background='darkblue', foreground='white', borderwidth=2)
    cal_inicio.grid(row=0, column=1, padx=10, pady=5)

    Label(frame_busqueda, text="Fecha de fin:", fg="white", bg="#001d37").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    cal_fin = DateEntry(frame_busqueda, width=12, background='darkblue', foreground='white', borderwidth=2)
    cal_fin.grid(row=1, column=1, padx=10, pady=5)

    # Conexión a la base de datos
    base_datos = Base()
    conexion = base_datos.conectar()
    if not conexion:
        messagebox.showerror("Error", "No se pudo conectar a la base de datos.")
        return
    cursor = conexion.cursor()

    try:
        cursor.execute("SELECT DISTINCT status FROM paquetes") #Distinct elimna los duplicados
        status_disponibles = [fila[0] for fila in cursor.fetchall()] #Obtiene los status para el combo box

        Label(frame_busqueda, text="Seleccionar Status:", fg="white", bg="#001d37").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        combo_status = ttk.Combobox(frame_busqueda, values=status_disponibles, width=15)
        if status_disponibles:
            combo_status.set(status_disponibles[0])
        combo_status.grid(row=2, column=1, padx=10, pady=5)

        def generar_grafica():
            fecha_inicio = cal_inicio.get_date()
            fecha_fin = cal_fin.get_date()
            status = combo_status.get()

            campo_fecha = "fecha_recibido" if status == "Entregado" else "fecha_preparado"

            cursor.execute(f"""
                SELECT {campo_fecha}
                FROM paquetes
                WHERE status = %s 
                AND {campo_fecha} BETWEEN %s AND %s
            """, (status, fecha_inicio, fecha_fin))

            datos = cursor.fetchall()
            if not datos:
                messagebox.showinfo("Sin resultados", "No se encontraron paquetes en ese rango de fechas.")
                return

            df = pd.DataFrame(datos, columns=[campo_fecha])
            df[campo_fecha] = pd.to_datetime(df[campo_fecha])
            conteo_diario = df.groupby(campo_fecha).size()

            # Crear figura
            fig, ax = plt.subplots(figsize=(8, 4), dpi=100)
            conteo_diario.plot(kind='bar', color='green', ax=ax)
            ax.set_title(f"Número de paquetes por día (Status: {status})")
            ax.set_xlabel("Fecha")
            ax.set_ylabel("Cantidad")
            ax.tick_params(axis='x', rotation=45)
            ax.grid(True)
            fig.tight_layout()

            # Crear nueva ventana (otra GUI)
            nueva_ventana = Toplevel(modificar)
            nueva_ventana.title("Gráfica de paquetes")
            nueva_ventana.geometry("900x500")
            nueva_ventana.configure(bg="#001d37")

            # Incrustar gráfica
            canvas = FigureCanvasTkAgg(fig, master=nueva_ventana)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)




        Button(frame_busqueda, text="Generar Gráfica", bg="#ff9418", fg="white", command=generar_grafica).grid(row=3, column=1, padx=10, pady=10)

    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Error al obtener datos: {err}")

    modificar.mainloop()
