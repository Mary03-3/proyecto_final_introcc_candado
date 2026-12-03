# momentos.py  ---  paso 2: los momentos de la pelicula donde el narrador tiene algo que decir
# Uso:  python3 semana4/momentos.py MUNDO
#
# Corre las tres generaciones sobre el nivel de equipo/guion.py y, en cada
# capitulo, muestra la primera vez que pasa cada cosa: el primer tropiezo, el
# primer retroceso, la primera poda, la solucion... con el numero de evento que
# muestra la pelicula. Esos numeros son los que van en el guion.
import sys
from comun import abrir
from peliculas import capitulos, cargar_guion, EN_PANTALLA

mundo, nombre = abrir(sys.argv)
guion = cargar_guion()
nivel = guion.NIVEL
print("Pelicula de %s, nivel %d (el que dice equipo/guion.py)." % (nombre, nivel))
for k, (titulo, eventos, total) in enumerate(capitulos(mundo, nombre, nivel), start=1):
    print()
    corte = "" if len(eventos) == total else "  (la pelicula muestra los primeros %d de %d)" % (len(eventos), total)
    print("Capitulo %d, %s: %d eventos%s" % (k, titulo, len(eventos), corte))
    print("  %6s  %s" % (0, "comienza el capitulo"))
    vistos = set()
    pila_max = max(e[3] for e in eventos)
    for (n, tipo, nota, pila) in eventos:
        if tipo not in vistos:
            vistos.add(tipo)
            print("  %6d  primer %-9s %s" % (n, EN_PANTALLA[tipo], nota))
        if pila == pila_max and "pila" not in vistos:
            vistos.add("pila")
            print("  %6d  pila maxima (%d)" % (n, pila))
    print("  %6d  ultimo evento" % eventos[-1][0])
