import os
import subprocess
import sys

# Nombre del entorno virtual
venv_path = "env"

# Verificar si el entorno virtual existe, si no, crearlo
if not os.path.exists(venv_path):
    print("Creando entorno virtual...")
    subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)

# Determinar la ruta de los ejecutables en el entorno virtual (para Linux)
pip_exec = os.path.join(venv_path, "bin", "pip")
python_exec = os.path.join(venv_path, "bin", "python")

# Asegurar que pip está disponible
if not os.path.exists(pip_exec):
    print("Error: pip no se encontró en el entorno virtual. Instalando manualmente...")
    subprocess.run([python_exec, "-m", "ensurepip", "--default-pip"], check=True)

# Verificar nuevamente si pip está disponible después de instalarlo
if not os.path.exists(pip_exec):
    print("Error crítico: pip sigue sin estar disponible en el entorno virtual.")
    sys.exit(1)

# Actualizar pip dentro del entorno virtual
print("Actualizando pip en el entorno virtual...")
subprocess.run([python_exec, "-m", "pip", "install", "--upgrade", "pip"], check=True)

# Instalar dependencias en el entorno virtual
print("Instalando dependencias en el entorno virtual...")
dependencias = [
    "matplotlib", "numpy", "pillow"
]
subprocess.run([python_exec, "-m", "pip", "install", "--no-cache-dir"] + dependencias, check=True)

# Ejecutar la aplicación Tkinter con el entorno virtual
print("Iniciando la aplicación...")
try:
    subprocess.run([python_exec, "app.py"], check=True)
except subprocess.CalledProcessError as e:
    print(f"Error al ejecutar la aplicación: {e}")
    sys.exit(1)
