# software_empresa_python

Pequeña aplicación de gestión de suministros con interfaz gráfica (Tkinter) y base de datos SQLite.  
Incluye: gestión de productos y proveedores, registro de ventas, gráficas con `matplotlib` y persistencia en `suministros.db`.

---

## 🚀 Características principales

- Interfaz gráfica desarrollada con **Tkinter**.
- Base de datos **SQLite** (`suministros.db`) para productos, proveedores y ventas.
- Módulos organizados: `app.py`, `metodos.py`, `producto.py`, `proveedor.py`, `database.py`.
- Visualización de datos con **matplotlib** y cálculos con **numpy**.
- Script `setup.py` que crea un entorno virtual e instala dependencias (opcional).

---

## Requisitos

- Python 3.8+ (se recomienda 3.10+).
- Módulos (puedes instalarlos manualmente o con el archivo `requirements.txt` sugerido abajo):
  - `matplotlib`
  - `numpy`
  - `Pillow` (si se van a manipular imágenes)
- `tkinter` y `sqlite3` (incluidos en la mayoría de distribuciones de Python).

**requirements.txt sugerido**
```
matplotlib
numpy
Pillow
```

---

## Instalación y ejecución

### Opción A — (recomendado) Crear entorno virtual y ejecutar manualmente

Linux / macOS:
```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python app.py
```

Windows (PowerShell):
```powershell
python -m venv env
.\env\Scripts\Activate.ps1      # o .\env\Scriptsctivate.bat en cmd
pip install -r requirements.txt
python app.py
```

### Opción B — Usar `setup.py` incluido
> `setup.py` en el proyecto crea un venv y ejecuta `app.py`. Si prefieres este flujo, simplemente:
```bash
python setup.py
```
> Nota: `setup.py` asume rutas típicas de entorno virtual en Linux (env/bin). En Windows ajusta manualmente o instala dependencias y corre `app.py` como en la Opción A.

---

## Uso básico

1. Inicia la aplicación (`python app.py`).
2. Usa la interfaz para:
   - Añadir / editar / eliminar **productos**.
   - Añadir / editar / eliminar **proveedores**.
   - Registrar ventas (se guarda en la tabla `ventas`).
3. Las gráficas y reportes se generan con `matplotlib` (desde la GUI).

---

## Estructura del proyecto (resumen)

```
software_empresa_python-main/
├─ app.py               # Punto de entrada y GUI principal
├─ metodos.py           # Funciones/operaciones sobre datos y GUI auxiliares
├─ producto.py          # Clase/función para operaciones de productos
├─ proveedor.py         # Clase/función para operaciones de proveedores
├─ database.py          # Clase Database (SQLite wrapper)
├─ setup.py             # Script para crear venv e instalar dependencias
├─ suministros.db       # Base de datos SQLite (si está incluida)
├─ README.md            # (este archivo)
└─ Proyecto_Final_...pdf # Documentación/entrega externa
```

---

## Base de datos

- Archivo: `suministros.db` (SQLite)
- Tablas principales:
  - `productos` (id, nombre, descripcion, cantidad, precio, ubicacion, referencia, color, proveedor_id, ...)
  - `proveedores` (id, nombre, telefono, direccion, cif, email, ...)
  - `ventas` (id, producto_id, cantidad, total, ...)

Si quieres reiniciar la BD, puedes eliminar `suministros.db` y la aplicación recreará las tablas al iniciarse (según la lógica de `Database.create_tables()` y/o inicialización implementada).

---

## Ejemplos rápidos

- **Iniciar aplicación**:
  ```bash
  python app.py
  ```

- **Crear entorno + ejecutar** (Linux/macOS):
  ```bash
  python3 -m venv env
  source env/bin/activate
  pip install matplotlib numpy Pillow
  python app.py
  ```

---

## Sugerencias de mejoras (ideas para próximas versiones)

- Añadir un `requirements.txt` oficial (si aceptas, lo genero).
- Añadir tests unitarios para funciones de `metodos.py`, `producto.py` y `database.py`.
- Externalizar configuración (p. ej. ruta BD) mediante un `config.yaml` o variables de entorno.
- Añadir exportación a CSV/XLSX de inventario y ventas.
- Internationalización (i18n) para soportar varios idiomas.
- Mejor manejo de dependencias en `setup.py` para compatibilidad Windows (usar `sys.platform`).
- Añadir un instalador o un ejecutable con PyInstaller para distribuir a usuarios sin Python.

---

## Cómo contribuir

1. Haz un fork del repositorio.
2. Crea una rama feature: `git checkout -b feat/nueva-funcion`.
3. Realiza cambios, añade tests y abre un pull request describiendo el cambio.

---

## Contacto

Si quieres que prepare el `requirements.txt`, un bloque de badges, o que adapte el `setup.py` para Windows, dímelo y lo preparo.  

---
https://youtu.be/9X64pzXCgbo
