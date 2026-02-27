import sqlite3, os
from config import Config

DATABASE = Config.DATABASE


def init_db():
    """
    Crea la tabla 'datos' si no existe. Llamar manualmente si la DB no está creada.
    """
    os.makedirs(Config.DATABASE_FOLDER, exist_ok=True)

    db = sqlite3.connect(DATABASE)
    try:
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS CULTIVOS (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                FECHA TEXT,
                GENETICA TEXT,
                ULTIMO_RIEGO TEXT,
                ESTADO BOOL,
                CANTIDAD INT
                )
        """)
        
        db.commit()
    finally:
        db.close()

def get_db():
    """
    Obtiene (o crea) una conexión a la base de datos por contexto de petición.
    No se comparte la conexión entre hilos.
    """
    if 'db' not in g:
        # puedes añadir detect_types o timeout si lo necesitas
        g.db = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
        # opcional: filas como dict
        g.db.row_factory = sqlite3.Row
    return g.db

def cargar_db(datos):
    conn = sqlite3.connect(DATABASE)
    try:
        conn.executemany(
            """INSERT INTO CULTIVOS 
               (FECHA, GENETICA, ULTIMO_RIEGO, ESTADO, CANTIDAD) 
               VALUES (?, ?, ?, ?, ?)""",datos
        )
        conn.commit()
    finally:
        conn. close()

def obtener_datos(tabla):
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute(f"SELECT * FROM {tabla}")
    datos = cursor.fetchall()
    
    conn.close()
    return datos

def borrar_id(id_cultivo: int) -> None:
    conn = sqlite3.connect(DATABASE)
    try:
        conn.execute("DELETE FROM CULTIVOS WHERE id = ?", (id_cultivo,))
        conn.commit()
    finally:
        conn.close()

init_db()