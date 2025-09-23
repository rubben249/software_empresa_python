# software_empresa_python

Small supply management application with a graphical interface (Tkinter) and SQLite database.  
Includes: product and supplier management, sales records, charts with `matplotlib`, and persistence in `suministros.db`.

---

## 🚀 Main Features

- Graphical interface built with **Tkinter**.
- **SQLite** database (`suministros.db`) for products, suppliers, and sales.
- Organized modules: `app.py`, `metodos.py`, `producto.py`, `proveedor.py`, `database.py`.
- Data visualization with **matplotlib** and calculations with **numpy**.
- `setup.py` script to create a virtual environment and install dependencies (optional).

---

## Requirements

- Python 3.8+ (3.10+ recommended).
- Modules (install manually or with the suggested `requirements.txt` below):
  - `matplotlib`
  - `numpy`
  - `Pillow` (if handling images)
- `tkinter` and `sqlite3` (included in most Python distributions).

**Suggested requirements.txt**
```
matplotlib
numpy
Pillow
```

---

## Installation and Execution

### Option A — (recommended) Create a virtual environment and run manually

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
.\env\Scripts\Activate.ps1      # or .\env\Scriptsctivate.bat in cmd
pip install -r requirements.txt
python app.py
```

### Option B — Use included `setup.py`
> `setup.py` in the project creates a venv and runs `app.py`. If you prefer this workflow, simply:
```bash
python setup.py
```
> Note: `setup.py` assumes typical Linux venv paths (env/bin). On Windows adjust manually or install dependencies and run `app.py` as in Option A.

---

## Basic Usage

1. Start the application (`python app.py`).
2. Use the interface to:
   - Add / edit / delete **products**.
   - Add / edit / delete **suppliers**.
   - Register sales (saved in the `ventas` table).
3. Charts and reports are generated with `matplotlib` (from the GUI).

---

## Project Structure (summary)

```
software_empresa_python-main/
├─ app.py               # Entry point and main GUI
├─ metodos.py           # Functions/operations on data and GUI helpers
├─ producto.py          # Class/functions for product operations
├─ proveedor.py         # Class/functions for supplier operations
├─ database.py          # Database class (SQLite wrapper)
├─ setup.py             # Script to create venv and install dependencies
├─ suministros.db       # SQLite database (if included)
├─ README.md            # (this file)
└─ Proyecto_Final_...pdf # Documentation/final report
```

---

## Database

- File: `suministros.db` (SQLite)
- Main tables:
  - `productos` (id, name, description, quantity, price, location, reference, color, supplier_id, ...)
  - `proveedores` (id, name, phone, address, tax_id, email, ...)
  - `ventas` (id, product_id, quantity, total, ...)

If you want to reset the DB, you can delete `suministros.db` and the application will recreate the tables on startup (according to `Database.create_tables()` logic and/or initialization).

---

## Quick Examples

- **Start application**:
  ```bash
  python app.py
  ```

- **Create venv + run** (Linux/macOS):
  ```bash
  python3 -m venv env
  source env/bin/activate
  pip install matplotlib numpy Pillow
  python app.py
  ```

---

## Improvement Suggestions (future versions)

- Add unit tests for functions in `metodos.py`, `producto.py`, and `database.py`.
- Externalize configuration (e.g., DB path) via a `config.yaml` or environment variables.
- Internationalization (i18n) for multiple languages.
- Add an installer or executable with PyInstaller for users without Python.

---

## How to Contribute

1. Fork the repository.
2. Create a feature branch: `git checkout -b feat/new-feature`.
3. Make changes, add tests, and open a pull request describing the update.

---

## Video
https://youtu.be/9X64pzXCgbo
