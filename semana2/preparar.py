# preparar.py  ---  paso 6: deja la carpeta equipo/ apuntando al mundo del equipo
# Uso:  python3 semana2/preparar.py MUNDO
#
# Hace dos cosas y nada mas:
#   1. cambia equipo/correr.py, que era el de la cueva, para que corra su mundo;
#   2. crea equipo/g3_MUNDO.py, la generacion 3, que por ahora es una copia
#      exacta de la generacion 2.
# No borra nada. Si equipo/g3_MUNDO.py ya existe, no lo toca.
import os
import sys
from comun import abrir, RAIZ

mundo, nombre = abrir(sys.argv)
PREGUNTAS = {
    "bodega": "¿Cómo despacha Pixie la carga, si las cajas solo se empujan?",
    "cofre": "¿En qué orden abre Pixie las puertas, si cada llave sirve una vez?",
    "hielo": "¿Cómo llega Pixie a la salida, si solo frena al chocar?",
    "candado": "¿Cuál es la clave, dados los intentos anotados en la pared?",
    "vecindario": "¿Quién tiene el conejo?",
    "fiesta": "¿Cómo se arma la mesa sin peleas?",
    "apagon": "¿Dónde van los faroles para alumbrar todo el salón?",
    "campamento": "¿Dónde armó su carpa cada excursionista?",
    "archipielago": "¿Cómo se conectan todas las islas con puentes?",
    "trasteo": "¿Cabe todo en el camión, y cómo queda acomodado?",
    "puente": "¿Cruzan todos antes de que se apague la linterna?",
    "mula": "¿Qué ruta entre planetas entrega más café?",
}
EQUIPO = os.path.join(RAIZ, "equipo")
CORRER = os.path.join(EQUIPO, "correr.py")
G3 = os.path.join(EQUIPO, "g3_%s.py" % nombre)
if not os.path.exists(CORRER):
    print("No existe equipo/correr.py. Hagan primero el paso 8 de la guia de la semana 1.")
    sys.exit(1)

# ---- 1. correr.py
with open(CORRER, encoding="utf-8") as f:
    texto = f.read()
if '"mundos", "%s"' % nombre in texto:
    print("equipo/correr.py ya apuntaba a %s. No se cambio." % nombre)
elif '"mundos", "cueva"' not in texto:
    print("equipo/correr.py no es el de la cueva y no apunta a %s." % nombre)
    print("Alguien lo cambio a mano. Pidanle ayuda al profesor antes de seguir.")
    sys.exit(1)
else:
    cambios = [
        ("la pelicula de la cueva", "la pelicula de " + nombre),
        ('"mundos", "cueva")', '"mundos", "%s")' % nombre),
        ("import g3_rastreador", "import g3_" + nombre),
        ('"Camina hasta que no puede más y solo entonces pregunta si sigue vivo."',
         '"Decide todo y solo al final pregunta si rompió una regla."'),
        ('"Pregunta después de cada paso. Cae, pero se devuelve por el hilo y prueba otro camino."',
         '"Pregunta después de cada decisión y se devuelve apenas algo falla."'),
        ('(g3_rastreador, "Generación 3 · rastreador", "Lleva una libreta. Siente la brisa, deduce dónde está el pozo y cuenta el aceite.", 3)',
         '(g3_%s, "Generación 3 · sin nombre", "Por ahora es una copia de la generación 2.", 3)' % nombre),
        ('"cueva_%s_nivel%d.html"', '"%s_%%s_nivel%%d.html"' % nombre),
        ('"Hay pozos que no se ven y el farol tiene el aceite contado. ¿Por dónde llega Pixie al cofre?"',
         '"%s"' % PREGUNTAS.get(nombre, "")),
    ]
    for (viejo, nuevo) in cambios:
        if viejo not in texto:
            print("No encontre en equipo/correr.py el texto:", viejo)
            print("Pidanle ayuda al profesor antes de seguir.")
            sys.exit(1)
        texto = texto.replace(viejo, nuevo)
    with open(CORRER, "w", encoding="utf-8") as f:
        f.write(texto)
    print("Cambiado: equipo/correr.py ahora corre el mundo %s." % nombre)

# ---- 2. la generacion 3
if os.path.exists(G3):
    print("equipo/g3_%s.py ya existia. No se toco." % nombre)
else:
    with open(os.path.join(RAIZ, "ejemplo_hacienda", "g2_con_hilo.py"), encoding="utf-8") as f:
        lineas = f.readlines()
    inicio = [i for i, l in enumerate(lineas) if l.startswith("def resolver")][0]
    encabezado = (
        "# g3_%s.py  ---  generacion 3 del equipo\n"
        "#\n"
        "# Por ahora es una copia exacta de la generacion 2. En la semana 3 le\n"
        "# agregan las reglas de su mundo, cada una escrita aqui como implicacion:\n"
        "#   Regla 1. Si ..., entonces ...\n"
        "\n\n" % nombre)
    with open(G3, "w", encoding="utf-8") as f:
        f.write(encabezado + "".join(lineas[inicio:]))
    print("Creado:   equipo/g3_%s.py (una copia de la generacion 2)." % nombre)

# ---- 3. el guion, vacio por ahora
GUION = os.path.join(EQUIPO, "guion.py")
with open(GUION, encoding="utf-8") as f:
    viejo = f.read()
if "NIVEL = 3\nGUION = [\n    (1, 0, \"Hola, Pixie. No sabes nada de esta cueva" in viejo:
    with open(GUION, "w", encoding="utf-8") as f:
        f.write("# guion.py  ---  lo que dice el narrador de la pelicula\n"
                "#\n"
                "# Vacio por ahora: el guion se escribe en la semana 4. El modelo esta en\n"
                "# ejemplo_cueva/guion.py. NIVEL es el nivel de la pelicula.\n"
                "NIVEL = 2\n"
                "GUION = []\n")
    print("Vaciado:  equipo/guion.py (era el de la cueva; ahora la pelicula es del nivel 2).")
else:
    print("equipo/guion.py no era el de la cueva. No se toco.")
