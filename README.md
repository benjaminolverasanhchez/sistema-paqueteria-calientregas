# Sistema de Gestión de Paquetería — Calientregas

Aplicación de escritorio desarrollada en **Python** con interfaz gráfica en **Tkinter** y base de datos **MySQL** para administrar las operaciones de envío, seguimiento y control de usuarios de la empresa de paquetería **Calientregas**.

## 📋 Módulos y Funcionalidades

* **Autenticación y Roles (`Login.py`):** Inicio de sesión diferenciado que redirige al panel de Administrador (`principal_admin.py`) o al panel de Usuario operativo (`principal_usuario.py`).
* **Panel de Administrador:**
  * **Gestión de Envíos (CRUD):** Registro (`agregar_admin.py`), consulta (`consulta_admin.py`), modificación (`modificar_admin.py`) y eliminación (`borrar_admin.py`) de paquetes.
  * **Control de Usuarios:** Alta de nuevos usuarios y permisos (`agrega_usuarios.py`).
  * **Reportes Gráficos:** Visualización estadística de envíos y métricas (`consultaGrafica_admin.py`).
* **Panel de Usuario:** Consulta rápida del estado y detalles de paquetes (`consulta_usuario.py`).

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3
* **Interfaz Gráfica:** Tkinter (`imagenes/` para iconografía y recursos visuales)
* **Base de Datos:** MySQL (`lp.sql` y módulo de conexión `BaseDeDatos.py`)
* **Gráficas:** Matplotlib / librerías de visualización en Python

## 📁 Estructura del Proyecto

* `Login.py`: Punto de entrada de la aplicación y validación de credenciales.
* `BaseDeDatos.py`: Capa de conexión y consultas SQL hacia MySQL.
* `lp.sql`: Script SQL con la estructura de tablas y registros iniciales de la base de datos.
* `Instructivo_Proyecto.txt`: Guía rápida de configuración y uso del sistema.
* `imagenes/`: Iconos, logotipos y recursos gráficos utilizados en las ventanas.

## 🚀 Instalación y Ejecución

1. **Base de Datos:** Crea una base de datos en MySQL (XAMPP / MySQL Workbench) e importa el archivo `lp.sql`.
2. **Conexión:** Verifica las credenciales de host, usuario y contraseña en `BaseDeDatos.py`.
3. **Dependencias:** Instala los conectores y librerías gráficas necesarias (por ejemplo, `mysql-connector-python`, `pillow`, `matplotlib`).
4. **Ejecución:** Inicia el sistema ejecutando el archivo de acceso:
   ```bash
   python Login.py
