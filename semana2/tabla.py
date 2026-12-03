# tabla.py  ---  paso 10: la tabla de los cuatro niveles, guardada en equipo/tabla.txt
# Uso:  python3 semana2/tabla.py
#
# Corre  python3 equipo/correr.py tabla , muestra lo que sale y lo guarda
# en equipo/tabla.txt (en UTF-8, para que se lea bien en GitHub).
import os
import subprocess
import sys
import time

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CORRER = os.path.join(RAIZ, "equipo", "correr.py")
if not os.path.exists(CORRER):
    print("No existe equipo/correr.py. Hagan primero el paso 8 de la guia de la semana 1.")
    sys.exit(1)
print("Corriendo las tres generaciones en los cuatro niveles. Puede tardar hasta un minuto...")
entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
antes = time.time()
r = subprocess.run([sys.executable, CORRER, "tabla"], capture_output=True, env=entorno)
salida = r.stdout.decode("utf-8") + r.stderr.decode("utf-8")
print(salida.rstrip("\n"))
if r.returncode != 0:
    print("La tabla no termino. Lean el error de arriba; no se guardo nada.")
    sys.exit(1)
with open(os.path.join(RAIZ, "equipo", "tabla.txt"), "w", encoding="utf-8") as f:
    f.write(salida)
print("Guardada en equipo/tabla.txt (%.0f segundos)." % (time.time() - antes))
