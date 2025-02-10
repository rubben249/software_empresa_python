from database import Database

class Producto:
    def __init__(self, db):
        self.db = db

    def obtener_todos_con_proveedor(self):
        """Obtiene todos los productos junto con el nombre del proveedor"""
        query = """
        SELECT p.id, p.nombre, p.descripcion, p.cantidad, p.precio, p.ubicacion, 
               p.referencia, p.color, prov.nombre 
        FROM productos p 
        LEFT JOIN proveedores prov ON p.proveedor_id = prov.id
        """
        return self.db.fetch_all(query)

    def obtener_por_id(self, producto_id):
        """Obtiene un producto por su ID"""
        query = "SELECT * FROM productos WHERE id = ?"
        return self.db.fetch_one(query, (producto_id,))

    def actualizar(self, producto_id, nombre, descripcion, cantidad, precio, proveedor_id):
        """Actualiza un producto"""
        query = """
        UPDATE productos 
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, proveedor_id = ? 
        WHERE id = ?
        """
        self.db.execute_query(query, (nombre, descripcion, cantidad, precio, proveedor_id, producto_id))

    def eliminar(self, producto_id):
        """Elimina un producto"""
        query = "DELETE FROM productos WHERE id = ?"
        self.db.execute_query(query, (producto_id,))

    def obtener_todos(self):
        """Obtiene todos los productos sin información del proveedor"""
        query = "SELECT id, nombre FROM productos"
        return self.db.fetch_all(query)

    def crear(self, nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id):
        """Crea un nuevo producto"""
        query = """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        self.db.execute_query(query, (nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id))
