import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def _init_db():
    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cur = conn.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS registro DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci")
    cur.execute("USE registro")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id_usuario INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(100),
            apellido VARCHAR(100),
            email VARCHAR(150),
            contrasena VARCHAR(300),
            telefono VARCHAR(20),
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            ultimo_ingreso TIMESTAMP NULL,
            activo TINYINT DEFAULT 1,
            foto VARCHAR(255)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tareas (
            id_tarea INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT,
            titulo VARCHAR(200),
            descripcion TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_limite DATE,
            hora_limite TIME,
            prioridad VARCHAR(100),
            clasificacion VARCHAR(100),
            estado VARCHAR(50),
            CONSTRAINT fk_usuario_tarea FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
                ON DELETE CASCADE ON UPDATE CASCADE
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """)
    conn.commit()
    conn.close()

_init_db()

class Database:
    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="registro"
        )
