# peliculas.py  ---  lo que comparten momentos.py y revisar_guion.py
#
# Corre las tres generaciones del equipo sobre un nivel, igual que equipo/correr.py,
# y devuelve los eventos de cada capitulo tal como los numera la pelicula.
import importlib
import os
import sys
from comun import RAIZ

MAX_EVENTOS = 1300           # los mismos que deja entrar equipo/correr.py en cada capitulo
EN_PANTALLA = {"avanzar": "avanza", "rechazar": "tropieza", "deducir": "deduce",
               "podar": "poda", "retroceder": "retrocede", "solucion": "SOLUCION"}


def cargar_guion():
    sys.path.insert(0, os.path.join(RAIZ, "equipo"))
    try:
        import guion
    except ModuleNotFoundError:
        print("No existe equipo/guion.py. Hagan primero el paso 7 de la guia de la semana 2.")
        sys.exit(1)
    return guion


def capitulos(mundo, nombre, nivel):
    """Lista de (titulo, eventos, total) para las tres generaciones. Cada evento es (numero, tipo, nota, pila)."""
    from bitacora import Bitacora
    import g1_a_ciegas
    import g2_con_hilo
    sys.path.insert(0, os.path.join(RAIZ, "equipo"))
    try:
        g3 = importlib.import_module("g3_%s" % nombre)
    except ModuleNotFoundError:
        print("No existe equipo/g3_%s.py. Hagan primero el paso 7 de la guia de la semana 2." % nombre)
        sys.exit(1)
    caso = mundo.cargar(nivel)
    salida = []
    for (agente, titulo) in ((g1_a_ciegas, "Generacion 1"), (g2_con_hilo, "Generacion 2"), (g3, "Generacion 3")):
        bit = Bitacora(titulo)
        agente.resolver(mundo, caso, bit)
        eventos = []
        for i, (tipo, estado, nota, pila) in enumerate(bit.eventos[:MAX_EVENTOS]):
            eventos.append((i + 1, tipo, nota, pila))
        salida.append((titulo, eventos, bit.total()))
    return salida
