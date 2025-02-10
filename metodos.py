import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
import numpy as np
import sqlite3
import os
from database import Database
from producto import Producto
from proveedor import Proveedor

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

# centrar_ventana(): Función para centrar una ventana en la pantalla
def centrar_ventana(ventana, ancho=400, alto=300):
    ventana.update_idletasks()
    screen_width = ventana.winfo_screenwidth()
    screen_height = ventana.winfo_screenheight()
    
    x = (screen_width // 2) - (ancho // 2)  # Centrar en el eje X
    y = (screen_height // 2) - (alto // 2)  # Centrar en el eje Y

    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")  # Posiciona la ventana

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

# cerrar_y_abrir(): Función para cerrar la ventana en la que estamos y abre a la siguiente
def cerrar_y_abrir(ventana_actual, nueva_funcion):
    ventana_actual.destroy()
    nueva_funcion()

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