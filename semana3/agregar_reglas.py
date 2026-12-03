# agregar_reglas.py  ---  paso 4: el lugar donde van las reglas de la generacion 3
# Uso:  python3 semana3/agregar_reglas.py MUNDO
#
# Cambia equipo/g3_MUNDO.py, que hasta hoy era una copia de la generacion 2:
#   1. le agrega una funcion regla_1 que todavia no descarta nada;
#   2. le agrega dos lineas al ciclo: antes de tomar una decision, pregunta a
#      las reglas, y si alguna la descarta, anota "podar" y pasa a la siguiente.
# Ademas crea equipo/INFORME.md con las cinco preguntas del informe, si no existe.
# No borra nada. Si el archivo ya tiene reglas, no lo toca.
import os
import sys
from comun import abrir, RAIZ

mundo, nombre = abrir(sys.argv)
G3 = os.path.join(RAIZ, "equipo", "g3_%s.py" % nombre)
if not os.path.exists(G3):
    print("No existe equipo/g3_%s.py. Hagan primero el paso 7 de la guia de la semana 2." % nombre)
    sys.exit(1)
with open(G3, encoding="utf-8") as f:
    texto = f.read()

CICLO = ("    for decision in mundo.opciones(caso, estado):\n"
         "        nuevo = mundo.aplicar(caso, estado, decision)\n")
CICLO_NUEVO = ("    for decision in mundo.opciones(caso, estado):\n"
               "        regla = descartada(mundo, caso, estado, decision)\n"
               "        if regla != \"\":                                    # una regla asegura que por ahi no hay solucion\n"
               "            bit.registrar(\"podar\", estado, regla)\n"
               "            continue\n"
               "        nuevo = mundo.aplicar(caso, estado, decision)\n")
REGLAS = '''# ----------------------------------------------------------------- las reglas
# Cada regla recibe el estado y una decision que TODAVIA NO se ha tomado.
# Devuelve True solo si puede asegurar que esa decision no lleva a ninguna
# solucion. Si no esta segura, devuelve False: en la duda, no se poda.
# La primera linea del docstring es la frase que sale en la pelicula.


def regla_1(mundo, caso, estado, decision):
    """Regla 1: (escriban aqui la regla en pocas palabras)."""
    return False


REGLAS = [regla_1]          # las reglas que usa el agente; para apagar una, quitenla de esta lista


def descartada(mundo, caso, estado, decision):
    """El texto de la primera regla que descarta la decision, o "" si ninguna la descarta."""
    for regla in REGLAS:
        if regla(mundo, caso, estado, decision):
            return regla.__doc__.strip().split("\\n")[0]
    return ""


# ----------------------------------------------------------------- la busqueda (la de la generacion 2, con las reglas)
'''

if "REGLAS = [" in texto:
    print("equipo/g3_%s.py ya tenia reglas. No se toco." % nombre)
elif CICLO not in texto or "def resolver" not in texto:
    print("equipo/g3_%s.py ya no es la copia de la generacion 2 y no tiene la lista REGLAS." % nombre)
    print("Alguien lo cambio a mano. Pidanle ayuda al profesor antes de seguir.")
    sys.exit(1)
else:
    i = texto.index("def resolver")
    texto = texto[:i] + REGLAS + texto[i:]
    texto = texto.replace(CICLO, CICLO_NUEVO)
    with open(G3, "w", encoding="utf-8") as f:
        f.write(texto)
    print("Cambiado: equipo/g3_%s.py tiene ahora regla_1 (vacia) y pregunta a las reglas antes de cada decision." % nombre)

INFORME = os.path.join(RAIZ, "equipo", "INFORME.md")
if os.path.exists(INFORME):
    print("equipo/INFORME.md ya existia. No se toco.")
else:
    with open(INFORME, "w", encoding="utf-8") as f:
        f.write("# Informe del equipo: %s\n\n"
                "Integrantes: \n\n"
                "## 1. El mundo\n\n"
                "Qué es un estado, qué es una decisión y qué reglas tiene el mundo.\n\n"
                "## 2. El árbol a mano\n\n"
                "![Árbol del nivel 1](arbol_nivel1.jpg)\n\n"
                "Nodos sin contar la raíz: . Pasos de la generación 2 en el nivel 1: .\n\n"
                "## 3. Las reglas\n\n"
                "**Regla 1.** Si ..., entonces ...\n\n"
                "Por qué es verdadera: \n\n"
                "## 4. La tabla\n\n"
                "(Peguen aquí equipo/tabla.txt y escriban qué muestran los números.)\n\n"
                "## 5. Lo que salió mal\n\n"
                "Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.\n" % nombre)
    print("Creado:   equipo/INFORME.md con las cinco preguntas del informe.")
