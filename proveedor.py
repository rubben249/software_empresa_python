from database import Database

class Proveedor:
    def __init__(self, db):
        self.db = db

    def obtener_todos(self):
        """Obtiene todos los proveedores"""
        query = "SELECT id, nombre, telefono, direccion, cif, email FROM proveedores"
        return self.db.fetch_all(query)

    def obtener_por_id(self, proveedor_id):
        """Obtiene un proveedor por su ID"""
        query = "SELECT id, nombre, telefono, direccion FROM proveedores WHERE id = ?"
        return self.db.fetch_one(query, (proveedor_id,))

    def actualizar(self, proveedor_id, nombre, telefono, direccion):
        """Actualiza los datos de un proveedor"""
        query = """
        UPDATE proveedores 
        SET nombre = ?, telefono = ?, direccion = ? 
        WHERE id = ?
        """
        self.db.execute_query(query, (nombre, telefono, direccion, proveedor_id))

    def eliminar(self, proveedor_id):
        """Elimina un proveedor"""
        query = "DELETE FROM proveedores WHERE id = ?"
        self.db.execute_query(query, (proveedor_id,))

    def crear(self, nombre, telefono, direccion, cif, email):
        """Crea un nuevo proveedor"""
        query = """
        INSERT INTO proveedores (nombre, telefono, direccion, cif, email) 
        VALUES (?, ?, ?, ?, ?)
        """
        self.db.execute_query(query, (nombre, telefono, direccion, cif, email))
