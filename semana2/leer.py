# leer.py  ---  paso 1: un archivo de Python con sus lineas numeradas
# Uso:  python3 semana2/leer.py g2        la generacion 2
#       python3 semana2/leer.py g1        la generacion 1
#       python3 semana2/leer.py equipo/correr.py      cualquier otro archivo
#
# Los numeros de linea son los mismos que mostrara trazar.py en el paso 2.
import os
import sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ATAJOS = {"g1": os.path.join("ejemplo_hacienda", "g1_a_ciegas.py"),
          "g2": os.path.join("ejemplo_hacienda", "g2_con_hilo.py")}

if len(sys.argv) < 2:
    print("Falta el archivo. Por ejemplo:  python3 semana2/leer.py g2")
    sys.exit(1)
ruta = ATAJOS.get(sys.argv[1], sys.argv[1])
if not os.path.isabs(ruta):
    ruta = os.path.join(RAIZ, ruta)
if not os.path.exists(ruta):
    print("No existe el archivo", sys.argv[1])
    sys.exit(1)
with open(ruta, encoding="utf-8") as f:
    numero = 0
    for linea in f:
        numero = numero + 1
        print("%3d | %s" % (numero, linea.rstrip("\n")))
