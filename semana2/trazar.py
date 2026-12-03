# trazar.py  ---  paso 2: el arbol de busqueda, con la linea del codigo que hizo cada cosa
# Uso:  python3 semana2/trazar.py MUNDO              generacion 2, nivel 1, todo
#       python3 semana2/trazar.py MUNDO 1 g1 30      generacion 1, nivel 1, primeros 30 eventos
#       python3 semana2/trazar.py MUNDO 2 g3         la generacion 3 del equipo, nivel 2
#
# Cada fila es un evento de la bitacora. La sangria es la pila: cuantas
# decisiones hay tomadas. Al final de la fila va la linea del agente que
# llamo a bit.registrar, para que la busquen con leer.py.
import os
import sys
from comun import abrir

mundo, nombre = abrir(sys.argv)
nivel = int(sys.argv[2]) if len(sys.argv) > 2 else 1
cual = sys.argv[3] if len(sys.argv) > 3 else "g2"
cuantos = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
from bitacora import Bitacora
import g1_a_ciegas
import g2_con_hilo
agente = {"g1": g1_a_ciegas, "g2": g2_con_hilo}.get(cual)
if cual == "g3":                                  # la generacion 3 del equipo (desde la semana 3)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "equipo"))
    try:
        agente = __import__("g3_" + nombre)
    except ModuleNotFoundError:
        print("No existe equipo/g3_%s.py. Hagan primero el paso 7 de la guia de la semana 2." % nombre)
        sys.exit(1)
if agente is None:
    print("La generacion debe ser g1, g2 o g3.")
    sys.exit(1)

EN_PANTALLA = {"avanzar": "avanza", "rechazar": "tropieza", "deducir": "deduce",
               "podar": "poda", "retroceder": "retrocede", "solucion": "SOLUCION"}


class BitacoraConLineas(Bitacora):
    """Una bitacora que ademas anota desde que linea del agente la llamaron."""
    def __init__(self, nombre):
        Bitacora.__init__(self, nombre)
        self.lineas = []

    def registrar(self, tipo, estado=None, nota=""):
        quien = sys._getframe(1)                  # el agente que llamo a registrar
        self.lineas.append(quien.f_lineno)
        Bitacora.registrar(self, tipo, estado, nota)


bit = BitacoraConLineas(cual)
bit.tope = cuantos
try:
    agente.resolver(mundo, mundo.cargar(nivel), bit)
except StopIteration:
    pass
archivo = os.path.basename(agente.__file__)
print("%s sobre %s, nivel %d.  La sangria es la pila. A la derecha, la linea de %s."
      % (cual.upper(), nombre, nivel, archivo))
print()
numero = 0
for (tipo, estado, nota, pila) in bit.eventos:
    numero = numero + 1
    sangria = pila - 1 if tipo == "avanzar" else pila    # el avance se dibuja en el piso de donde sale
    texto = "%s%s %s" % ("|  " * sangria, EN_PANTALLA[tipo], nota)
    print("%4d  %-66s linea %d" % (numero, texto[:66], bit.lineas[numero - 1]))
if bit.tope is not None and bit.total() >= bit.tope:
    print("... (se detuvo en el evento %d)" % bit.tope)
else:
    c = bit.cuenta
    print()
    print("%d eventos: %d avanza, %d tropieza, %d retrocede, %d solucion. Pila maxima: %d."
          % (bit.total(), c["avanzar"], c["rechazar"], c["retroceder"], c["solucion"], bit.maxima))
