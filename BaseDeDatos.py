import mysql.connector

class Base:
    def __init__(self):
        self.config = {
            "user": "root",
            "password": "",
            "host": "localhost",
            "database": "lp",
            "port": 3306
        }

    def conectar(self):
        try:
            return mysql.connector.connect(**self.config)
        except mysql.connector.Error as err:
            print(f"Error al conectar a la base de datos: {err}")
            return None

    # Método para validar usuario y contraseña
    def validar_usuario(self, usuario, contrasena):
        conexion = self.conectar()
        if not conexion:
            return None

        try:
            cursor = conexion.cursor(dictionary=True)
            consulta = """
                SELECT ID_usuario, nombre, contraseña, rol FROM usuarios 
                WHERE nombre = %s
            """
            cursor.execute(consulta, (usuario,))
            resultado = cursor.fetchone()

            # Verificar si el usuario existe y la contraseña coincide
            if resultado and resultado["contraseña"] == contrasena:
                return resultado  # Devuelve el usuario encontrado
            return None
        except mysql.connector.Error as err:
            print(f"Error al validar usuario: {err}")
            return None
        finally:
            cursor.close()
            conexion.close()
            
    def insertar_paquete(self, nombre, descripcion, status, recibido, preparado, id_cliente, direccion):
        conexion = self.conectar()
        if not conexion:
            return False, "No se pudo conectar a la base de datos."

        try:
            cursor = conexion.cursor()
            consulta = """
                INSERT INTO paquetes (nombre, descripcion, status, fecha_recibido, fecha_preparado, ID_cliente, direccion)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(consulta, (nombre, descripcion, status, recibido, preparado, id_cliente, direccion))
            conexion.commit()
            return True, "Paquete insertado correctamente."
        except Exception as e:
            return False, f"Error al insertar paquete: {e}"
        finally:
            cursor.close()
            conexion.close()
    
    def borrar_paquete_por_id(self, id_paquete):
        conexion = self.conectar()
        if not conexion:
            return False, "No se pudo conectar a la base de datos."

        try:
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM paquetes WHERE ID_paquete = %s", (id_paquete,))
            conexion.commit()
            if cursor.rowcount == 0:
                return False, "No se encontró un paquete con ese ID."
            return True, "Paquete borrado correctamente."
        except Exception as e:
            return False, f"Error al borrar: {e}"
        finally:
            cursor.close()
            conexion.close()
    
    def obtener_ids_paquetes(self):
        conexion = self.conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT ID_paquete FROM paquetes")
        ids = [str(row[0]) for row in cursor.fetchall()]
        conexion.close()
        return ids

    def obtener_paquete_por_id(self, id_paquete):
        conexion = self.conectar()
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM paquetes WHERE ID_paquete = %s", (id_paquete,))
        paquete = cursor.fetchone()
        conexion.close()
        return paquete

    def actualizar_paquete(self, id_paquete, nombre, descripcion, direccion, status, fecha_recibido, fecha_preparado):
        conexion = self.conectar()
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE paquetes SET 
                nombre = %s,
                descripcion = %s,
                direccion = %s,
                status = %s,
                fecha_recibido = %s,
                fecha_preparado = %s
            WHERE ID_paquete = %s
        """, (nombre, descripcion, direccion, status, fecha_recibido, fecha_preparado, id_paquete))
        conexion.commit()
        conexion.close()
    
    def siguente_id_paquete(self):
        try:
            conexion = self.conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT MAX(ID_paquete) FROM paquetes")  
            resultado = cursor.fetchone()
            conexion.close()
            if resultado[0] is None:
                return 1  # Si no hay ninguno, empieza en 1
            return resultado[0] + 1
        except Exception as e:
            print(f"Error al obtener el siguiente id_paquete: {e}")
            return None
    
    def obtener_usuarios(self):
        query = "SELECT ID_usuario FROM usuarios"
        resultados = self.consultar(query)
        return resultados
    
    def obtener_ids_clientes(self):
        try:
            conexion = self.conectar()
            cursor = conexion.cursor()
           
            cursor.execute("SELECT ID_usuario FROM usuarios WHERE rol = 'usuario'")  
            ids = [str(fila[0]) for fila in cursor.fetchall()]
            conexion.close()
            return ids
        except Exception as e:
            print(f"Error al obtener IDs de clientes: {e}")
            return []
        
    def obtener_ids_paquetes_por_usuario(self, id_usuario):
        try:
            conexion = self.conectar()
            if not conexion:
                return []

            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT ID_paquete FROM paquetes WHERE ID_cliente = %s", (id_usuario,))
            resultados = cursor.fetchall()
            return [fila['ID_paquete'] for fila in resultados]
        except Exception as e:
            print(f"Error al obtener IDs: {e}")
            return []
        finally:
            if 'cursor' in locals():
                cursor.close()
            if 'conexion' in locals():
                conexion.close()
                
    def siguiente_id_usuario(self):
        conexion = self.conectar()
        if not conexion:
            return None

        try:
            cursor = conexion.cursor()
            cursor.execute("SELECT MAX(ID_usuario) FROM usuarios")
            resultado = cursor.fetchone()
            conexion.close()
            return 1 if resultado[0] is None else resultado[0] + 1
        except Exception as e:
            print(f"Error al obtener el siguiente ID de usuario: {e}")
            return None

                
    def insertar_usuario(self, nombre, contrasena, rol):
        conexion = self.conectar()
        if not conexion:
            return False, "No se pudo conectar a la base de datos."

        try:
            id_usuario = self.siguiente_id_usuario()
            if id_usuario is None:
                return False, "No se pudo generar el ID de usuario."

            cursor = conexion.cursor()
            consulta = """
                INSERT INTO usuarios (ID_usuario, nombre, contraseña, rol)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(consulta, (id_usuario, nombre, contrasena, rol))
            conexion.commit()
            return True, "Usuario agregado correctamente."
        except Exception as e:
            return False, f"Error al insertar usuario: {e}"
        finally:
            cursor.close()
            conexion.close()








   