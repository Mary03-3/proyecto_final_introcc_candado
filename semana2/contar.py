# contar.py  ---  paso 5: cuantas veces le pregunta cada generacion al mundo
# Uso:  python3 semana2/contar.py MUNDO
#
# Envuelve tres funciones del contrato con un contador y corre las dos
# generaciones en los niveles 1 y 2. No cambia nada del mundo ni del agente.
import sys
from comun import abrir

mundo, nombre = abrir(sys.argv)
from bitacora import Bitacora
import g1_a_ciegas
import g2_con_hilo

veces = {}


def contando(nombre_funcion):
    original = getattr(mundo, nombre_funcion)
    def envuelta(*argumentos):
        veces[nombre_funcion] = veces[nombre_funcion] + 1
        return original(*argumentos)
    setattr(mundo, nombre_funcion, envuelta)


for f in ("opciones", "aplicar", "viola"):
    contando(f)

print("%-6s %-12s %10s %10s %10s %10s" % ("nivel", "generacion", "opciones", "aplicar", "viola", "soluciones"))
for nivel in (1, 2):
    caso = mundo.cargar(nivel)
    for (agente, titulo) in ((g1_a_ciegas, "G1 a ciegas"), (g2_con_hilo, "G2 con hilo")):
        for f in ("opciones", "aplicar", "viola"):
            veces[f] = 0
        s = agente.resolver(mundo, caso, Bitacora(titulo, grabar=False))
        print("%-6d %-12s %10d %10d %10d %10d" % (nivel, titulo, veces["opciones"], veces["aplicar"], veces["viola"], s))
