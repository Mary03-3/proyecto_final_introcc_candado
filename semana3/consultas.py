# consultas.py  ---  paso 1: lo que se le puede preguntar a su mundo, ademas del contrato
# Uso:  python3 semana3/consultas.py MUNDO
#
# La generacion 2 solo usa el contrato. La generacion 3 puede usar tambien
# estas funciones, que son propias de cada mundo. Con ellas se escriben las reglas.
import inspect
import sys
from comun import abrir

mundo, nombre = abrir(sys.argv)
CONTRATO = {"casos", "cargar", "inicio", "completo", "opciones", "aplicar", "viola",
            "decir", "respuesta", "pistas", "dibujar"}
propias = []
for n, f in inspect.getmembers(mundo, inspect.isfunction):
    if n.startswith("_") or n in CONTRATO or f.__module__ != mundo.__name__:
        continue
    propias.append((inspect.getsourcelines(f)[1], n, f))
print("Consultas propias de %s (ademas del contrato):" % nombre)
print()
for (_, n, f) in sorted(propias):
    doc = (inspect.getdoc(f) or "(sin explicacion)").split("\n")[0]
    print("  %s%s" % (n, inspect.signature(f)))
    print("      %s" % doc)
print()
print("Para verlas por dentro: python3 semana2/leer.py mundos/%s/mundo.py" % nombre)
