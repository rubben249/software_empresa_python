import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import os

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
        return self.cursor.fetchone()  # <-- Este método es el que estaba faltando

    def close(self):
        """Cierra la conexión con la base de datos"""
        self.conn.close()


    def create_tables(self):
        """Crea las tablas si no existen."""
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

    def execute_query(self, query, params=()):
        """Ejecuta una consulta SQL."""
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor

    def fetch_all(self, query, params=()):
        """Ejecuta una consulta y devuelve todos los resultados."""
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close(self):
        """Cierra la conexión con la base de datos."""
        self.conn.close()

class Producto:
    def __init__(self, db):
        self.db = db

    def obtener_todos(self):
        """Obtiene todos los productos sin información del proveedor"""
        query = """
        SELECT id, nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id 
        FROM productos
        """
        return self.db.fetch_all(query)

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

    def crear(self, nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id):
        """Crea un nuevo producto"""
        query = """
        INSERT INTO productos (nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id) 
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """
        self.db.execute_query(query, (nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id))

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

DB_NAME = "suministros.db"

intentos_restantes = 3  # Variable global para contar intentos fallidos en el login

# Conectar con la base de datos
def conectar_db():
    conn = sqlite3.connect("suministros.db")
    cursor = conn.cursor()
    
    # Crear tabla de usuarios
    cursor.execute('''CREATE TABLE IF NOT EXISTS usuarios (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        usuario TEXT UNIQUE,
                        clave TEXT,
                        rol TEXT)''')
    
    # Crear tabla de productos
    cursor.execute('''CREATE TABLE IF NOT EXISTS productos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT,
                        descripcion TEXT,
                        cantidad INTEGER,
                        precio REAL,
                        ubicacion TEXT,
                        referencia TEXT,
                        color TEXT)''')
    
    # Crear tabla de proveedores
    cursor.execute('''CREATE TABLE IF NOT EXISTS proveedores (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nombre TEXT,
                        telefono TEXT,
                        direccion TEXT,
                        cif TEXT,
                        email TEXT)''')
    
    # Crear tabla de ventas
    cursor.execute('''CREATE TABLE IF NOT EXISTS ventas (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        producto_id INTEGER,
                        cantidad INTEGER,
                        total REAL,
                        FOREIGN KEY (producto_id) REFERENCES productos(id))''')
    
    conn.commit()
    return conn

# inicializar_datos(): Función para insertar datos iniciales en la base de datos
def inicializar_datos():
    conn = conectar_db()
    cursor = conn.cursor()
    
    usuarios = [
        ("admin1", "1234", "admin"),
        ("admin2", "5678", "admin"),
        ("user1", "abcd", "usuario"),
        ("user2", "efgh", "usuario"),
        ("user3", "ijkl", "usuario")
    ]
    for usuario, clave, rol in usuarios:
        cursor.execute("INSERT OR IGNORE INTO usuarios (usuario, clave, rol) VALUES (?, ?, ?)", (usuario, clave, rol))
    
        productos = [
            ("Teclado Mecánico", "Teclado RGB con switches rojos", 50, 45.99, "Almacén A", "TKM001", "Negro", 1),
            ("Mouse Inalámbrico", "Ratón óptico inalámbrico", 30, 25.50, "Almacén B", "MOU002", "Blanco", 2),
            ("Monitor 24''", "Monitor LED Full HD", 20, 150.00, "Almacén C", "MON003", "Negro", 1),
        ]
        
    for producto in productos:
        cursor.execute("INSERT OR IGNORE INTO productos (nombre, descripcion, cantidad, precio, ubicacion, referencia, color) VALUES (?, ?, ?, ?, ?, ?, ?)", producto)
    
    proveedores = [
        ("Tech Supplies S.A.", "912345678", "Calle Falsa 123, Madrid", "A12345678", "contacto@techsupplies.com"),
        ("Componentes Express", "934567890", "Av. Principal 456, Barcelona", "B98765432", "ventas@componentesexpress.com"),
        ("Hardware Plus", "911223344", "Calle Industrial 789, Valencia", "C23456789", "soporte@hardwareplus.com")
    ]
    for proveedor in proveedores:
        cursor.execute("INSERT OR IGNORE INTO proveedores (nombre, telefono, direccion, cif, email) VALUES (?, ?, ?, ?, ?)", proveedor)
    
    conn.commit()
    conn.close()

# verificar_columnas(): Función para ver que la base de datos tenga las columnas correspondientes en los productos
def verificar_columnas():
    conn = conectar_db()
    cursor = conn.cursor()
    
    cursor.execute("PRAGMA table_info(productos)")
    columnas = [col[1] for col in cursor.fetchall()]
    
    if "proveedor_id" not in columnas:
        print("📌 La columna 'proveedor_id' no existe. Se añadirá.")
        cursor.execute("ALTER TABLE productos ADD COLUMN proveedor_id INTEGER REFERENCES proveedores(id)")
        conn.commit()
    
    conn.close()

# verificar_o_crear_bd(): Función para verificar si la base de datos existe y crearla si no
def verificar_o_crear_bd():
    if not os.path.exists(DB_NAME):
        print("Base de datos no encontrada. Creándola...")
        conectar_db()  # Crea la estructura
        inicializar_datos()  # Inserta datos iniciales
        print("Base de datos creada exitosamente.")

# validar_login(): Función para validar el usuario y contraseña
def validar_login():
    global ventana
    global intentos_restantes
    
    usuario = entry_usuario.get()
    clave = entry_clave.get()
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT rol FROM usuarios WHERE usuario=? AND clave=?", (usuario, clave))
    resultado = cursor.fetchone()
    conn.close()

    if resultado:
        ventana.withdraw()  # Oculta la ventana principal en lugar de destruirla
        if resultado[0] == 'admin':
            intentos_restantes = 3 # Reiniciar intentos si el login es correcto
            abrir_admin()
        else:
            intentos_restantes = 3
            abrir_usuario()
    else:
        intentos_restantes -= 1
        if intentos_restantes > 0:
            messagebox.showerror("Error", f"Usuario o contraseña incorrectos. Intentos restantes: {intentos_restantes}")
        else:
            messagebox.showerror("Error", "Demasiados intentos fallidos. Cerrando la aplicación.")
            ventana.destroy()  # Solo destruir si falló demasiadas veces

# cerrar_y_abrir(): Función para cerrar la ventana en la que estamos y abre a la siguiente
def cerrar_y_abrir(ventana_actual, nueva_funcion):
    ventana_actual.destroy()
    nueva_funcion()

# centrar_ventana(): Función para centrar una ventana en la pantalla
def centrar_ventana(ventana, ancho=400, alto=300):
    ventana.update_idletasks()
    screen_width = ventana.winfo_screenwidth()
    screen_height = ventana.winfo_screenheight()
    
    x = (screen_width // 2) - (ancho // 2)  # Centrar en el eje X
    y = (screen_height // 2) - (alto // 2)  # Centrar en el eje Y

    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")  # Posiciona la ventana

# registrar_usuario(): Función encargada de registrar un nuevo usuario
def registrar_usuario():
    global ventana

    ventana_registro = tk.Tk()  # Nueva ventana de registro
    ventana_registro.title("Registro de Usuario")
    centrar_ventana(ventana_registro, 800, 800)

    tk.Label(ventana_registro, text="Usuario").pack()
    entry_usuario_nuevo = tk.Entry(ventana_registro)
    entry_usuario_nuevo.pack()

    tk.Label(ventana_registro, text="Contraseña").pack()
    entry_clave_nuevo = tk.Entry(ventana_registro, show="*")
    entry_clave_nuevo.pack()

    def guardar_usuario():
        usuario = entry_usuario_nuevo.get()
        clave = entry_clave_nuevo.get()
        conn = conectar_db()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO usuarios (usuario, clave, rol) VALUES (?, ?, 'usuario')", (usuario, clave))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Usuario registrado correctamente")
            ventana_registro.destroy()  # Cierra la ventana de registro
            abrir_usuario()  # Abre la ventana de usuario después del registro
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "El usuario ya existe")
            conn.close()

    tk.Button(ventana_registro, text="Registrar", command=guardar_usuario).pack()

# abrir_admin(): Función encargada de abrir la ventana de administrador
def abrir_admin():
    ventana_admin = tk.Toplevel()
    ventana_admin.title("Panel de Administrador")
    centrar_ventana(ventana_admin, 800, 800)
    aplicar_tema_oscuro(ventana_admin)

    tk.Label(ventana_admin, text="Bienvenido Administrador", bg="black", fg="white").pack()
    tk.Button(ventana_admin, text="Gestionar Productos", command=lambda: cerrar_y_abrir(ventana_admin, gestionar_productos), bg="black", fg="white").pack()
    tk.Button(ventana_admin, text="Gestionar Proveedores", command=lambda: cerrar_y_abrir(ventana_admin, gestionar_proveedores), bg="black", fg="white").pack()
    tk.Button(ventana_admin, text="Ver Gráficos", command=mostrar_graficos, bg="black", fg="white").pack()
    tk.Button(ventana_admin, text="Ver Inventario", command=ver_inventario, bg="black", fg="white").pack()
    tk.Button(ventana_admin, text="Mensajes", command=mostrar_mensajes, bg="red", fg="white").pack()
    tk.Button(ventana_admin, text="Salir", command=lambda: cerrar_y_abrir(ventana, validar_login), bg="black", fg="white").pack()

# mostrar_mensajes(): Función encargada de mostrar los mensajes de stock bajo
def mostrar_mensajes():
    ventana_mensajes = tk.Toplevel()
    ventana_mensajes.title("Mensajes de Stock Bajo")
    centrar_ventana(ventana_mensajes, 800, 800)

    tk.Label(ventana_mensajes, text="Productos con Stock Bajo", bg="black", fg="white", font=("Arial", 14, "bold")).pack()

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT p.id, p.nombre, p.cantidad, p.precio, prov.nombre, prov.telefono 
        FROM productos p 
        LEFT JOIN proveedores prov ON p.proveedor_id = prov.id
    """)
    productos = cursor.fetchall()
    conn.close()

    frame = tk.Frame(ventana_mensajes, bg="black")
    frame.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(frame, columns=("ID", "Nombre", "Cantidad", "Precio", "Proveedor", "Teléfono"), show="headings")
    
    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Cantidad", text="Cantidad")
    tree.heading("Precio", text="Precio")
    tree.heading("Proveedor", text="Proveedor")
    tree.heading("Teléfono", text="Teléfono")

    tree.column("ID", width=30, anchor=tk.CENTER)
    tree.column("Nombre", width=200, anchor=tk.W)
    tree.column("Cantidad", width=80, anchor=tk.CENTER)
    tree.column("Precio", width=100, anchor=tk.CENTER)
    tree.column("Proveedor", width=150, anchor=tk.W)
    tree.column("Teléfono", width=100, anchor=tk.CENTER)

    for producto in productos:
        producto_id, nombre, cantidad, precio, proveedor, telefono = producto
        if cantidad <= 90:
            tree.insert("", "end", values=producto, tags=("low_stock",))

    tree.tag_configure("low_stock", background="red", foreground="white")  # Color rojo para productos con stock bajo
    tree.pack(fill=tk.BOTH, expand=True)

    tk.Button(ventana_mensajes, text="Volver", command=ventana_mensajes.destroy, bg="black", fg="white").pack()

# mostrar_graficos(): Función encargada de mostrar los gráficos de inventario y ventas
def mostrar_graficos():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT nombre, cantidad, precio FROM productos")
    datos = cursor.fetchall()
    cursor.execute("SELECT p.nombre, SUM(v.cantidad), SUM(v.total) FROM ventas v JOIN productos p ON v.producto_id = p.id GROUP BY p.nombre")
    ventas = cursor.fetchall()
    conn.close()
    
    nombres, cantidades, precios = zip(*datos) if datos else ([], [], [])
    ventas_nombres, ventas_cantidades, ventas_totales = zip(*ventas) if ventas else ([], [], [])
    
    total_facturacion = sum(np.array(precios) * np.array(cantidades)) if precios and cantidades else 0
    total_ganado = sum(ventas_totales) if ventas_totales else 0
    
    plt.figure(figsize=(12, 4))
    
    # Gráfico de Inventario
    plt.subplot(1, 3, 1)
    plt.bar(nombres, cantidades, color='blue')
    plt.title("Inventario")
    plt.xticks(rotation=45)
    
    # Gráfico de Beneficio Estimado
    plt.subplot(1, 3, 2)
    plt.bar(nombres, np.array(precios) * np.array(cantidades), color='green')
    plt.title(f"Beneficio Estimado (Total: {total_facturacion:.2f}€)")
    plt.xticks(rotation=45)
    
    # Gráfico de Ventas Totales
    plt.subplot(1, 3, 3)
    plt.bar(ventas_nombres, ventas_totales, color='red')
    plt.title(f"Dinero Recaudado (Total: {total_ganado:.2f}€)")
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.show()

# gestionar_productos(): Función encargada de gestionar los productos
def gestionar_productos():
    ventana = tk.Toplevel()
    ventana.title("Gestionar Productos")
    centrar_ventana(ventana, 800, 800)
    tk.Button(ventana, text="Agregar Productos", command=lambda: cerrar_y_abrir(ventana, agregar_producto)).pack()
    tk.Button(ventana, text="Editar Productos", command=lambda: cerrar_y_abrir(ventana, editar_producto)).pack()
    tk.Button(ventana, text="Eliminar Productos", command=lambda: cerrar_y_abrir(ventana, eliminar_producto)).pack()
    tk.Button(ventana, text="Volver", command=lambda: cerrar_y_abrir(ventana, abrir_admin)).pack()

# editar_producto(): Función encargada de editar un producto
def editar_producto():
    ventana = tk.Toplevel()
    ventana.title("Editar Producto")
    centrar_ventana(ventana, 800, 800)

    # Crear instancias de la base de datos y objetos
    db = Database()
    producto = Producto(db)
    proveedor = Proveedor(db)

    productos = producto.obtener_todos_con_proveedor()  # Método corregido
    proveedores = proveedor.obtener_todos()

    tk.Label(ventana, text="Selecciona un Producto").pack()
    combo_productos = ttk.Combobox(ventana, values=[f"{p[0]} - {p[1]}" for p in productos])
    combo_productos.pack()

    tk.Label(ventana, text="Nuevo Nombre").pack()
    entry_nombre = tk.Entry(ventana)
    entry_nombre.pack()

    tk.Label(ventana, text="Nueva Descripción").pack()
    entry_desc = tk.Entry(ventana)
    entry_desc.pack()

    tk.Label(ventana, text="Nueva Cantidad").pack()
    entry_cantidad = tk.Entry(ventana)
    entry_cantidad.pack()

    tk.Label(ventana, text="Nuevo Precio").pack()
    entry_precio = tk.Entry(ventana)
    entry_precio.pack()

    tk.Label(ventana, text="Nuevo Proveedor").pack()
    combo_proveedores = ttk.Combobox(ventana, values=[f"{p[0]} - {p[1]}" for p in proveedores])
    combo_proveedores.pack()

    def cargar_datos():
        """Carga los datos del producto seleccionado asegurando que la base de datos esté abierta"""
        seleccionado = combo_productos.get().split(" - ")[0]
        if not seleccionado:
            messagebox.showerror("Error", "Debe seleccionar un producto")
            return

        # **Crear conexión antes de obtener los datos**
        db = Database()
        producto_obj = Producto(db)
        datos = producto_obj.obtener_por_id(int(seleccionado))
        db.close()  # Cerrar conexión después de obtener los datos

        if datos:
            entry_nombre.delete(0, tk.END)
            entry_nombre.insert(0, datos[1])

            entry_desc.delete(0, tk.END)
            entry_desc.insert(0, datos[2])

            entry_cantidad.delete(0, tk.END)
            entry_cantidad.insert(0, datos[3])

            entry_precio.delete(0, tk.END)
            entry_precio.insert(0, datos[4])

            # Asignar el proveedor correspondiente
            for prov in proveedores:
                if str(prov[0]) == str(datos[8]):
                    combo_proveedores.set(f"{prov[0]} - {prov[1]}")
                    break

    def actualizar_producto():
        """Actualiza los datos del producto seleccionado"""
        seleccionado = combo_productos.get().split(" - ")[0]
        if not seleccionado:
            messagebox.showerror("Error", "Debe seleccionar un producto")
            return

        nombre = entry_nombre.get()
        descripcion = entry_desc.get()
        cantidad = entry_cantidad.get()
        precio = entry_precio.get()
        proveedor_id = combo_proveedores.get().split(" - ")[0]

        if not nombre or not descripcion or not cantidad.isdigit() or not precio.replace('.', '', 1).isdigit():
            messagebox.showerror("Error", "Todos los campos deben ser llenados correctamente.")
            return

        # **Crear conexión antes de actualizar**
        db = Database()
        producto_obj = Producto(db)
        producto_obj.actualizar(int(seleccionado), nombre, descripcion, int(cantidad), float(precio), int(proveedor_id))
        db.close()  # Cerrar conexión después de actualizar

        messagebox.showinfo("Éxito", "Producto actualizado correctamente")
        ventana.destroy()
        gestionar_productos()

    # **Botones**
    tk.Button(ventana, text="Cargar Datos", command=cargar_datos).pack(pady=5)
    tk.Button(ventana, text="Actualizar", command=actualizar_producto).pack(pady=5)
    tk.Button(ventana, text="Volver", command=ventana.destroy).pack(pady=5)

# eliminar_producto(): Función encargada de eliminar un producto de la base de datos
def eliminar_producto():
    ventana = tk.Toplevel()
    ventana.title("Eliminar Producto")
    centrar_ventana(ventana, 800, 800)

    db = Database()
    producto = Producto(db)
    productos = producto.obtener_todos()
    db.close()

    tk.Label(ventana, text="Selecciona un Producto").pack()
    combo_productos = ttk.Combobox(ventana, values=[f"{p[0]} - {p[1]}" for p in productos])
    combo_productos.pack()

    def borrar_producto():
        seleccionado = int(combo_productos.get().split(" - ")[0])  # Obtiene el ID
        db = Database()
        producto = Producto(db)
        producto.eliminar(seleccionado)
        db.close()

        messagebox.showinfo("Éxito", "Producto eliminado correctamente")
        ventana.destroy()
        gestionar_productos()

    tk.Button(ventana, text="Eliminar", command=borrar_producto).pack()
    tk.Button(ventana, text="Volver", command=lambda: cerrar_y_abrir(ventana, gestionar_productos)).pack()

# agregar_producto(): Función encargada de agregar un producto a la base de datos
def agregar_producto():
    ventana_agregar = tk.Toplevel()
    ventana_agregar.title("Agregar Producto")
    centrar_ventana(ventana_agregar, 800, 800)

    db = Database()
    proveedor = Proveedor(db)
    proveedores = proveedor.obtener_todos()
    db.close()

    tk.Label(ventana_agregar, text="Nombre").pack()
    entry_nombre = tk.Entry(ventana_agregar)
    entry_nombre.pack()

    tk.Label(ventana_agregar, text="Descripción").pack()
    entry_desc = tk.Entry(ventana_agregar)
    entry_desc.pack()

    tk.Label(ventana_agregar, text="Cantidad").pack()
    entry_cant = tk.Entry(ventana_agregar)
    entry_cant.pack()

    tk.Label(ventana_agregar, text="Precio").pack()
    entry_precio = tk.Entry(ventana_agregar)
    entry_precio.pack()

    tk.Label(ventana_agregar, text="Ubicación").pack()
    entry_ubicacion = tk.Entry(ventana_agregar)
    entry_ubicacion.pack()

    tk.Label(ventana_agregar, text="Referencia").pack()
    entry_ref = tk.Entry(ventana_agregar)
    entry_ref.pack()

    tk.Label(ventana_agregar, text="Color").pack()
    entry_color = tk.Entry(ventana_agregar)
    entry_color.pack()

    tk.Label(ventana_agregar, text="Proveedor").pack()
    combo_proveedores = ttk.Combobox(ventana_agregar, values=[f"{p[0]} - {p[1]}" for p in proveedores])
    combo_proveedores.pack()

    def guardar_producto():
        db = Database()
        producto = Producto(db)
        proveedor_id = int(combo_proveedores.get().split(" - ")[0])  # Obtiene el ID del proveedor

        producto.crear(
            entry_nombre.get(),
            entry_desc.get(),
            int(entry_cant.get()),
            float(entry_precio.get()),
            entry_ubicacion.get(),
            entry_ref.get(),
            entry_color.get(),
            proveedor_id
        )
        db.close()

        messagebox.showinfo("Éxito", "Producto agregado correctamente")
        ventana_agregar.destroy()
        gestionar_productos()

    tk.Button(ventana_agregar, text="Guardar", command=guardar_producto).pack()
    tk.Button(ventana_agregar, text="Volver", command=lambda: cerrar_y_abrir(ventana_agregar, gestionar_productos)).pack()

# ver_inventario(): Función encargada de mostrar el inventario de productos
def ver_inventario():
    ventana_inv = tk.Toplevel()
    ventana_inv.title("Inventario")
    centrar_ventana(ventana_inv, 1200, 1200)

    db = Database()
    producto = Producto(db)
    productos = producto.obtener_todos_con_proveedor()
    db.close()

    frame = tk.Frame(ventana_inv)
    frame.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(frame, columns=("ID", "Nombre", "Descripción", "Cantidad", "Precio", "Ubicación", "Referencia", "Color", "Proveedor"), show="headings")

    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Descripción", text="Descripción")
    tree.heading("Cantidad", text="Cantidad")
    tree.heading("Precio", text="Precio")
    tree.heading("Ubicación", text="Ubicación")
    tree.heading("Referencia", text="Referencia")
    tree.heading("Color", text="Color")
    tree.heading("Proveedor", text="Proveedor")

    tree.column("ID", width=30, anchor=tk.CENTER)
    tree.column("Nombre", width=150, anchor=tk.W)
    tree.column("Descripción", width=200, anchor=tk.W)
    tree.column("Cantidad", width=80, anchor=tk.CENTER)
    tree.column("Precio", width=80, anchor=tk.CENTER)
    tree.column("Ubicación", width=100, anchor=tk.W)
    tree.column("Referencia", width=100, anchor=tk.W)
    tree.column("Color", width=80, anchor=tk.CENTER)
    tree.column("Proveedor", width=150, anchor=tk.W)

    for i, producto in enumerate(productos):
        tag = "even" if i % 2 == 0 else "odd"
        tree.insert("", "end", values=producto, tags=(tag,))

    tree.tag_configure("even", background="#E6E6E6")
    tree.tag_configure("odd", background="#C0C0C0")

    tree.pack(fill=tk.BOTH, expand=True)

    tk.Button(ventana_inv, text="Volver", command=ventana_inv.destroy).pack()

# gestionar_proveedores(): Función encargada de gestionar los proveedores
def gestionar_proveedores():
    ventana = tk.Toplevel()
    ventana.title("Gestionar Proveedores")
    centrar_ventana(ventana, 800, 800)
    
    tk.Button(ventana, text="Agregar Proveedor", command=lambda: cerrar_y_abrir(ventana, agregar_proveedor)).pack()
    tk.Button(ventana, text="Editar Proveedor", command=lambda: cerrar_y_abrir(ventana, editar_proveedor)).pack()
    tk.Button(ventana, text="Eliminar Proveedor", command=lambda: cerrar_y_abrir(ventana, eliminar_proveedor)).pack()
    tk.Button(ventana, text="Ver Todos los Proveedores", command=ver_proveedores).pack()
    tk.Button(ventana, text="Volver", command=lambda: cerrar_y_abrir(ventana, abrir_admin)).pack()

# editar_proveedor(): Función encargada de editar un proveedor
def editar_proveedor():
    ventana = tk.Toplevel()
    ventana.title("Editar Proveedor")
    centrar_ventana(ventana, 800, 800)

    db = Database()
    proveedor = Proveedor(db)
    proveedores = proveedor.obtener_todos()
    db.close()

    tk.Label(ventana, text="Selecciona un Proveedor").pack()
    combo_proveedores = ttk.Combobox(ventana, values=[f"{p[0]} - {p[1]}" for p in proveedores])
    combo_proveedores.pack()

    tk.Label(ventana, text="Nuevo Nombre").pack()
    entry_nombre = tk.Entry(ventana)
    entry_nombre.pack()

    tk.Label(ventana, text="Nuevo Teléfono").pack()
    entry_telefono = tk.Entry(ventana)
    entry_telefono.pack()

    tk.Label(ventana, text="Nueva Dirección").pack()
    entry_direccion = tk.Entry(ventana)
    entry_direccion.pack()

    def cargar_datos():
        seleccionado = int(combo_proveedores.get().split(" - ")[0])  # Obtiene el ID
        db = Database()
        proveedor = Proveedor(db)
        datos = proveedor.obtener_por_id(seleccionado)
        db.close()

        if datos:
            entry_nombre.delete(0, tk.END)
            entry_nombre.insert(0, datos[1])

            entry_telefono.delete(0, tk.END)
            entry_telefono.insert(0, datos[2])

            entry_direccion.delete(0, tk.END)
            entry_direccion.insert(0, datos[3])

    def actualizar_proveedor():
        seleccionado = int(combo_proveedores.get().split(" - ")[0])  # Obtiene el ID
        nombre = entry_nombre.get()
        telefono = entry_telefono.get()
        direccion = entry_direccion.get()

        db = Database()
        proveedor = Proveedor(db)
        proveedor.actualizar(seleccionado, nombre, telefono, direccion)
        db.close()

        messagebox.showinfo("Éxito", "Proveedor actualizado correctamente")
        ventana.destroy()
        gestionar_proveedores()

    tk.Button(ventana, text="Cargar Datos", command=cargar_datos).pack()
    tk.Button(ventana, text="Actualizar", command=actualizar_proveedor).pack()
    tk.Button(ventana, text="Volver", command=lambda: cerrar_y_abrir(ventana, gestionar_proveedores)).pack()

# eliminar_proveedor(): Función encargada de eliminar un proveedor de la base de datos
def eliminar_proveedor():
    ventana = tk.Toplevel()
    ventana.title("Eliminar Proveedor")
    centrar_ventana(ventana, 800, 800)

    db = Database()
    proveedor = Proveedor(db)
    proveedores = proveedor.obtener_todos()
    db.close()

    tk.Label(ventana, text="Selecciona un Proveedor").pack()
    combo_proveedores = ttk.Combobox(ventana, values=[f"{p[0]} - {p[1]}" for p in proveedores])
    combo_proveedores.pack()

    def borrar_proveedor():
        seleccionado = int(combo_proveedores.get().split(" - ")[0])  # Obtiene el ID

        db = Database()
        proveedor = Proveedor(db)
        proveedor.eliminar(seleccionado)
        db.close()

        messagebox.showinfo("Éxito", "Proveedor eliminado correctamente")
        ventana.destroy()
        gestionar_proveedores()

    tk.Button(ventana, text="Eliminar", command=borrar_proveedor).pack()
    tk.Button(ventana, text="Volver", command=lambda: cerrar_y_abrir(ventana, gestionar_proveedores)).pack()

# agregar_proveedor(): Función encargada de agregar un proveedor a la base de datos
def agregar_proveedor():
    ventana_proveedor = tk.Toplevel()
    ventana_proveedor.title("Agregar Proveedor")
    centrar_ventana(ventana_proveedor, 800, 800)

    tk.Label(ventana_proveedor, text="Nombre").pack()
    entry_nombre = tk.Entry(ventana_proveedor)
    entry_nombre.pack()
    
    tk.Label(ventana_proveedor, text="Teléfono").pack()
    entry_telefono = tk.Entry(ventana_proveedor)
    entry_telefono.pack()
    
    tk.Label(ventana_proveedor, text="Dirección").pack()
    entry_direccion = tk.Entry(ventana_proveedor)
    entry_direccion.pack()
    
    tk.Label(ventana_proveedor, text="CIF").pack()
    entry_cif = tk.Entry(ventana_proveedor)
    entry_cif.pack()
    
    tk.Label(ventana_proveedor, text="Email").pack()
    entry_email = tk.Entry(ventana_proveedor)
    entry_email.pack()
    
    def guardar_proveedor():
        nombre = entry_nombre.get().strip()
        telefono = entry_telefono.get().strip()
        direccion = entry_direccion.get().strip()
        cif = entry_cif.get().strip()
        email = entry_email.get().strip()

        if not nombre or not telefono or not direccion or not cif or not email:
            messagebox.showerror("Error", "Todos los campos son obligatorios.")
            return
        
        db = Database()
        proveedor = Proveedor(db)
        proveedor.crear(nombre, telefono, direccion, cif, email)
        db.close()

        messagebox.showinfo("Éxito", "Proveedor agregado correctamente")
        ventana_proveedor.destroy()
        gestionar_proveedores()

    tk.Button(ventana_proveedor, text="Guardar", command=guardar_proveedor).pack()
    tk.Button(ventana_proveedor, text="Volver", command=lambda: cerrar_y_abrir(ventana_proveedor, gestionar_proveedores)).pack()

# ver_proveedores(): Función encargada de mostrar la lista de proveedores
def ver_proveedores():
    ventana_proveedores = tk.Toplevel()
    ventana_proveedores.title("Lista de Proveedores")
    centrar_ventana(ventana_proveedores, 800, 800)  # Aplica la función de centrado

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, telefono, direccion, cif, email FROM proveedores")
    proveedores = cursor.fetchall()
    conn.close()

    frame = tk.Frame(ventana_proveedores)
    frame.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(frame, columns=("ID", "Nombre", "Teléfono", "Dirección", "CIF", "Email"), show="headings")

    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Teléfono", text="Teléfono")
    tree.heading("Dirección", text="Dirección")
    tree.heading("CIF", text="CIF")
    tree.heading("Email", text="Email")

    tree.column("ID", width=30, anchor=tk.CENTER)
    tree.column("Nombre", width=150, anchor=tk.W)
    tree.column("Teléfono", width=100, anchor=tk.CENTER)
    tree.column("Dirección", width=200, anchor=tk.W)
    tree.column("CIF", width=100, anchor=tk.CENTER)
    tree.column("Email", width=200, anchor=tk.W)

    # Configurar colores alternos
    tree.tag_configure("even", background="#E6E6E6")  # Gris claro
    tree.tag_configure("odd", background="#C0C0C0")   # Gris más oscuro

    for i, proveedor in enumerate(proveedores):
        tag = "even" if i % 2 == 0 else "odd"
        tree.insert("", "end", values=proveedor, tags=(tag,))

    tree.pack(fill=tk.BOTH, expand=True)

    tk.Button(ventana_proveedores, text="Volver", command=ventana_proveedores.destroy).pack()

# abrir_usuario(): Función encargada de abrir la ventana de usuario
def abrir_usuario():
    global ventana
    ventana_usuario = tk.Toplevel(ventana)  # Se asegura de que es una ventana secundaria
    ventana_usuario.title("Panel de Usuario")
    centrar_ventana(ventana_usuario, 800, 800)

    tk.Label(ventana_usuario, text="Bienvenido Usuario").pack()
    tk.Button(ventana_usuario, text="Comprar Productos", command=lambda: cerrar_y_abrir(ventana_usuario, comprar_productos)).pack()
    tk.Button(ventana_usuario, text="Salir", command=lambda: cerrar_y_abrir(ventana, validar_login)).pack()

    # Restaurar la ventana principal al cerrar usuario
    def on_closing():
        ventana.deiconify()  # Restaura la ventana principal
        ventana_usuario.destroy()

    ventana_usuario.protocol("WM_DELETE_WINDOW", on_closing)  # Maneja el cierre de la ventana de usuario

# comprar_productos(): Función encargada de la compra de productos
def comprar_productos():
    ventana_compra = tk.Toplevel(ventana)
    ventana_compra.title("Comprar Productos")
    centrar_ventana(ventana_compra, 800, 800)

    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, precio, cantidad FROM productos")
    productos = cursor.fetchall()
    conn.close()

    carrito = []

    def agregar_al_carrito():
        seleccionado = combo_productos.get()
        cantidad = int(entry_cantidad.get())
        for producto in productos:
            if producto[1] == seleccionado and cantidad <= producto[3]:  # Verifica stock
                carrito.append((producto[0], producto[1], producto[2], cantidad))
                messagebox.showinfo("Éxito", f"Agregado {cantidad} x {producto[1]} al carrito")
                return
        messagebox.showerror("Error", "Cantidad no disponible")

    def procesar_pago():
        tarjeta = entry_tarjeta.get()
        if len(tarjeta) < 16 or not tarjeta.isdigit():
            messagebox.showerror("Error", "Ingrese un número de tarjeta válido")
            return
        
        conn = conectar_db()
        cursor = conn.cursor()
        
        for producto in carrito:
            total_venta = producto[2] * producto[3]
            cursor.execute("UPDATE productos SET cantidad = cantidad - ? WHERE id = ?", (producto[3], producto[0]))
            cursor.execute("DELETE FROM productos WHERE cantidad <= 0")  # Elimina el producto si se agotó
            cursor.execute("INSERT INTO ventas (producto_id, cantidad, total) VALUES (?, ?, ?)", (producto[0], producto[3], total_venta))
        
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Pago exitoso", "Compra realizada con éxito")
        ventana_compra.destroy()  # Cierra la ventana de compra
        abrir_usuario()  # Regresa al menú de usuario


    tk.Label(ventana_compra, text="Selecciona un producto:").pack()
    combo_productos = ttk.Combobox(ventana_compra, values=[p[1] for p in productos])
    combo_productos.pack()

    tk.Label(ventana_compra, text="Cantidad:").pack()
    entry_cantidad = tk.Entry(ventana_compra)
    entry_cantidad.pack()

    tk.Button(ventana_compra, text="Agregar al carrito", command=agregar_al_carrito).pack()

    tk.Label(ventana_compra, text="Número de Tarjeta:").pack()
    entry_tarjeta = tk.Entry(ventana_compra)
    entry_tarjeta.pack()

    tk.Button(ventana_compra, text="Pagar", command=procesar_pago).pack()
    tk.Button(ventana_compra, text="Volver", command=lambda: cerrar_y_abrir(ventana_compra, abrir_usuario)).pack()

# aplicar_tema_oscuro(): Función para aplicar un tema oscuro a la ventana
def aplicar_tema_oscuro(ventana):
    """Aplica tema oscuro a la ventana dada."""
    ventana.configure(bg="black")  # Fondo negro
    
    # Configuración global del tema oscuro para widgets
    estilo = ttk.Style()
    estilo.theme_use("clam")  # Asegura compatibilidad
    estilo.configure("TButton", foreground="white", background="black", borderwidth=1)
    estilo.configure("TLabel", foreground="white", background="black")
    estilo.configure("TEntry", foreground="white", fieldbackground="black", borderwidth=1)
    estilo.configure("Treeview", background="#333333", foreground="white", fieldbackground="#333333")
    estilo.configure("Treeview.Heading", background="black", foreground="white")

def main():
    # Llamar a la función para verificar o crear la base de datos
    verificar_o_crear_bd()  # Verifica y crea la BD si no existe
    verificar_columnas()  # Asegura que la columna proveedor_id esté en productos

    # Crear ventana principal (Login)
    global ventana
    ventana = tk.Tk()
    ventana.title("Login")
    centrar_ventana(ventana, 800, 800)
    aplicar_tema_oscuro(ventana)  # Aplicar el tema oscuro

    # Interfaz de login con fondo negro y texto blanco
    tk.Label(ventana, text="Usuario", bg="black", fg="white").pack()
    global entry_usuario
    entry_usuario = tk.Entry(ventana, bg="black", fg="white", insertbackground="white", highlightbackground="white")
    entry_usuario.pack()

    tk.Label(ventana, text="Contraseña", bg="black", fg="white").pack()
    global entry_clave
    entry_clave = tk.Entry(ventana, show="*", bg="black", fg="white", insertbackground="white", highlightbackground="white")
    entry_clave.pack()

    tk.Button(ventana, text="Login", command=validar_login, bg="black", fg="white", highlightbackground="white").pack()
    tk.Button(ventana, text="Registrar", command=registrar_usuario, bg="black", fg="white", highlightbackground="white").pack()
    tk.Button(ventana, text="Salir", command=ventana.quit, bg="black", fg="white", highlightbackground="white").pack()

    # Ejecutar la interfaz gráfica
    ventana.mainloop()

# Verificar que el script se está ejecutando directamente
if __name__ == "__main__":
    main()
