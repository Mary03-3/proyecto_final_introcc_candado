# probar_regla.py  ---  paso 6: ¿la regla es verdadera? ¿cuanto ahorra?
# Uso:  python3 semana3/probar_regla.py MUNDO            niveles 1, 2 y 3
#       python3 semana3/probar_regla.py MUNDO 1 2 3 4    los niveles que digan
#
# Recorre el arbol completo de la generacion 2 y, en cada decision, le pregunta
# a cada regla de equipo/g3_MUNDO.py si la descartaria. Como recorre todo el
# arbol, sabe cuantas soluciones habia debajo de cada decision. Asi distingue:
#   - descartes buenos: debajo no habia ninguna solucion;
#   - descartes FALSOS: debajo habia al menos una solucion. Una sola basta para
#     saber que la regla es falsa, y el programa muestra ese caso.
# Solo sirve para reglas que miran el estado y la decision (sin libreta).
import importlib
import os
import sys
import traceback
from comun import abrir, RAIZ

mundo, nombre = abrir(sys.argv)
niveles = [int(x) for x in sys.argv[2:] if x.isdigit()] or [n for n in (1, 2, 3) if n in mundo.casos()]
sys.path.insert(0, os.path.join(RAIZ, "equipo"))
try:
    g3 = importlib.import_module("g3_%s" % nombre)
except ModuleNotFoundError:
    print("No existe equipo/g3_%s.py. Hagan primero el paso 7 de la guia de la semana 2." % nombre)
    sys.exit(1)
if not hasattr(g3, "REGLAS"):
    print("equipo/g3_%s.py no tiene la lista REGLAS. Hagan primero el paso 4 de esta guia." % nombre)
    sys.exit(1)
reglas = list(g3.REGLAS)
nombres = ["regla %d" % (i + 1) for i in range(len(reglas))] + ["todas juntas"]


def frase(r):
    return (r.__doc__ or r.__name__).strip().split("\n")[0]


def probar(caso):
    R = len(reglas)
    # por cada regla (y la combinacion): podas, tropiezos y pasos que evita, y el primer descarte falso
    cuenta = [{"podas": 0, "pasos": 0, "tropiezos": 0, "falso": None} for _ in range(R + 1)]

    def recorrer(estado, cortadas):
        """Devuelve (soluciones, pasos, tropiezos) del subarbol de la generacion 2."""
        if mundo.completo(caso, estado):
            return (1, 0, 0)
        sol = pasos = trop = 0
        for decision in mundo.opciones(caso, estado):
            dispara = []
            for i, r in enumerate(reglas):
                try:
                    dispara.append(bool(r(mundo, caso, estado, decision)))
                except Exception:
                    print("La %s fallo con un error de Python en el nivel %d, con el estado" % (nombres[i], caso["nivel"]))
                    print("   ", estado)
                    print("y la decision", repr(decision), "(%s):" % mundo.decir(caso, decision))
                    traceback.print_exc(limit=-1)
                    sys.exit(1)
            dispara.append(any(dispara))
            nuevas = [i for i in range(R + 1) if dispara[i] and i not in cortadas]
            nuevo = mundo.aplicar(caso, estado, decision)
            if mundo.viola(caso, nuevo) != "":
                s, p, t = 0, 0, 1
            else:
                s, p, t = recorrer(nuevo, cortadas | set(nuevas))
                p = p + 1
            for i in nuevas:
                c = cuenta[i]
                c["podas"] += 1
                c["pasos"] += p
                c["tropiezos"] += t
                if s > 0 and c["falso"] is None:
                    c["falso"] = (estado, decision, s)
            sol, pasos, trop = sol + s, pasos + p, trop + t
        return (sol, pasos, trop)

    total = recorrer(mundo.inicio(caso), set())
    return total, cuenta


print("Reglas de equipo/g3_%s.py:" % nombre)
for i, r in enumerate(reglas):
    print("  " + frase(r))
falsas = set()
for nivel in niveles:
    caso = mundo.cargar(nivel)
    (sol, pasos, trop), cuenta = probar(caso)
    print()
    print("Nivel %d. La generacion 2 da %d pasos y %d tropiezos, y halla %d solucion(es)." % (nivel, pasos, trop, sol))
    print("  %-13s %7s %16s %18s   %s" % ("", "podas", "pasos que evita", "tropiezos que evita", "veredicto"))
    for i in range(len(cuenta)):
        if i == len(reglas) and len(reglas) == 1:
            continue
        c = cuenta[i]
        if c["falso"] is not None:
            veredicto = "FALSA"
            falsas.add(i)
        elif c["podas"] == 0:
            veredicto = "no se uso"
        else:
            veredicto = "bien"
        print("  %-13s %7d %16d %18d   %s" % (nombres[i], c["podas"], c["pasos"], c["tropiezos"], veredicto))
    for i in range(len(cuenta)):
        c = cuenta[i]
        if c["falso"] is not None and i < len(reglas):
            estado, decision, s = c["falso"]
            print()
            print("  La %s es FALSA. Descarto \"%s\" desde el estado" % (nombres[i], mundo.decir(caso, decision)))
            print("     %r" % (estado,))
            print("  y por ahi habia %d solucion(es). Una regla verdadera nunca descarta una solucion." % s)
print()
if falsas:
    print("Hay reglas falsas. Corrijanlas o quitenlas de REGLAS antes de seguir.")
else:
    print("Ninguna regla descarto una solucion en los niveles probados.")
    print("Con todas juntas, la generacion 3 deberia dar en la tabla: pasos y tropiezos de la")
    print("generacion 2 menos los que evita, y tantas podas como las de la ultima fila.")
