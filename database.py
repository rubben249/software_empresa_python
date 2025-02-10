import sqlite3

class Database:
    def __init__(self, db_name="suministros.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

    def execute_query(self, query, params=()):
        """Ejecuta una consulta SQL con parámetros y guarda los cambios"""
        self.cursor.execute(query, params)
        self.conn.commit()

    def fetch_all(self, query, params=()):
        """Ejecuta una consulta y devuelve todos los resultados"""
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def fetch_one(self, query, params=()):
        """Ejecuta una consulta y devuelve un solo resultado"""
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

    def close(self):
        """Cierra la conexión con la base de datos"""
        self.conn.close()

    def create_tables(self):
        """Crea las tablas si no existen"""
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS usuarios (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                usuario TEXT UNIQUE,
                                clave TEXT,
                                rol TEXT)''')
        
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS productos (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                nombre TEXT,
                                descripcion TEXT,
                                cantidad INTEGER,
                                precio REAL,
                                ubicacion TEXT,
                                referencia TEXT,
                                color TEXT,
                                proveedor_id INTEGER,
                                FOREIGN KEY (proveedor_id) REFERENCES proveedores(id))''')

        self.cursor.execute('''CREATE TABLE IF NOT EXISTS proveedores (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                nombre TEXT,
                                telefono TEXT,
                                direccion TEXT,
                                cif TEXT,
                                email TEXT)''')
        
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS ventas (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                producto_id INTEGER,
                                cantidad INTEGER,
                                total REAL,
                                FOREIGN KEY (producto_id) REFERENCES productos(id))''')

        self.conn.commit()
