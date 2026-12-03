# revisar_entrega.py  ---  paso 12: la lista de chequeo de la entrega final, corrida por el computador
# Uso:  python3 semana4/revisar_entrega.py MUNDO
#
# Revisa lo que se puede revisar sin leer: que esten los archivos, que la tabla
# cumpla las tres comprobaciones del enunciado, que el guion tenga voz y que todo
# este subido. Lo que no puede revisar (si el argumento de una regla es correcto,
# si el narrador explica porques) lo dice al final.
import glob
import os
import subprocess
import sys
from comun import abrir, RAIZ

mundo, nombre = abrir(sys.argv)
EQ = os.path.join(RAIZ, "equipo")
bien = []
mal = []


def revisa(condicion, texto_bien, texto_mal):
    (bien if condicion else mal).append(texto_bien if condicion else texto_mal)


# ---- archivos
for archivo in ("correr.py", "g3_%s.py" % nombre, "guion.py", "tabla.txt", "INFORME.md", "EQUIPO.md"):
    revisa(os.path.exists(os.path.join(EQ, archivo)), "Esta equipo/" + archivo, "Falta equipo/" + archivo)
fotos = glob.glob(os.path.join(EQ, "arbol_nivel1*"))
revisa(len(fotos) > 0, "Esta la foto del arbol (%d archivo(s))" % len(fotos), "Falta la foto del arbol: equipo/arbol_nivel1.jpg")
bitacoras = glob.glob(os.path.join(EQ, "ia_*.md"))
revisa(len(bitacoras) >= 2, "Hay %d bitacoras de IA" % len(bitacoras), "Hay %d bitacoras de IA; debe haber una por integrante (equipo/ia_NOMBRE.md)" % len(bitacoras))

# ---- la tabla
entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
r = subprocess.run([sys.executable, os.path.join(EQ, "correr.py"), "tabla"], capture_output=True, env=entorno)
salida = r.stdout.decode("utf-8")
if r.returncode != 0:
    mal.append("equipo/correr.py tabla no termina: " + r.stderr.decode("utf-8").strip().splitlines()[-1])
else:
    filas = {}
    for linea in salida.splitlines()[1:]:
        p = linea.split()
        if p and p[0].isdigit():
            g = p[2]                                           # "1", "2" o "3"
            filas[(int(p[0]), g)] = [int(x) for x in p[-5:]]   # soluciones, pasos, tropiezos, deduce, poda
    niveles = sorted(set(n for (n, g) in filas))
    iguales = all(filas[(n, "1")][0] == filas[(n, "2")][0] == filas[(n, "3")][0] for n in niveles)
    revisa(iguales, "Las tres generaciones hallan lo mismo en los %d niveles" % len(niveles),
           "En algun nivel las generaciones no hallan lo mismo: hay una regla falsa")
    if 3 in niveles:
        t2, t3 = filas[(3, "2")][2], filas[(3, "3")][2]
        revisa(t3 < t2, "En el nivel 3 la generacion 3 tropieza menos que la 2 (%d contra %d)" % (t3, t2),
               "En el nivel 3 la generacion 3 no tropieza menos que la 2 (%d contra %d)" % (t3, t2))
    usa = sum(filas[(n, "3")][3] + filas[(n, "3")][4] for n in niveles)
    revisa(usa > 0, "La generacion 3 deduce o poda (%d veces en total)" % usa, "La generacion 3 no deduce ni poda: no tiene reglas")
    guardada = ""
    if os.path.exists(os.path.join(EQ, "tabla.txt")):
        with open(os.path.join(EQ, "tabla.txt"), encoding="utf-8") as f:
            guardada = f.read()
    revisa(guardada.strip() == salida.strip(), "equipo/tabla.txt esta al dia",
           "equipo/tabla.txt no coincide con la tabla de hoy: corran python3 semana2/tabla.py")

# ---- guion, voces y pelicula
sys.path.insert(0, EQ)
try:
    import guion
    n = len(guion.GUION)
    revisa(8 <= n <= 12, "El guion tiene %d lineas" % n, "El guion tiene %d lineas; deben ser entre 8 y 12" % n)
    faltan = []
    for (k, e, _) in guion.GUION:
        if not any(os.path.exists(os.path.join(EQ, "voces", "g%d_e%03d%s" % (k, e, x))) for x in (".mp3", ".wav", ".m4a", ".ogg")):
            faltan.append("g%d_e%03d" % (k, e))
    revisa(not faltan, "Todas las lineas del guion tienen audio", "Les falta el audio de: " + ", ".join(faltan))
    peli = os.path.join(EQ, "%s_sala_nivel%d.html" % (nombre, guion.NIVEL))
    revisa(os.path.exists(peli), "Esta la pelicula del nivel %d" % guion.NIVEL,
           "Falta la pelicula equipo/%s_sala_nivel%d.html: corran python3 equipo/correr.py" % (nombre, guion.NIVEL))
    if os.path.exists(peli):
        fuentes = [os.path.join(EQ, "guion.py")] + glob.glob(os.path.join(EQ, "voces", "*")) + [os.path.join(EQ, "g3_%s.py" % nombre)]
        vieja = any(os.path.getmtime(f) > os.path.getmtime(peli) for f in fuentes if os.path.exists(f))
        revisa(not vieja, "La pelicula es posterior al guion, las voces y la generacion 3",
               "La pelicula es anterior a algun cambio del guion, las voces o la generacion 3: vuelvan a correr python3 equipo/correr.py")
except ModuleNotFoundError:
    mal.append("Falta equipo/guion.py")

# ---- git
estado = subprocess.run(["git", "status", "--porcelain", "--branch"], capture_output=True, cwd=RAIZ).stdout.decode("utf-8", "replace")
lineas = estado.splitlines()
pendientes = [l for l in lineas[1:] if not l.endswith("__pycache__/")]
revisa(not pendientes, "No hay cambios sin guardar", "Hay cambios sin commit:\n      " + "\n      ".join(pendientes[:8]))
revisa(lineas and "ahead" not in lineas[0], "Todo lo guardado esta subido", "Hay commits sin subir: hagan git push")
fuera = [l for l in pendientes if not l[3:].startswith("equipo/")]
revisa(not fuera, "No hay cambios fuera de equipo/", "Hay cambios fuera de equipo/; no los suban (git restore ARCHIVO)")

print("Revision de la entrega de %s\n" % nombre)
for t in bien:
    print("  bien   " + t)
for t in mal:
    print("  FALTA  " + t)
print()
print("Esto no lo revisa el computador; revisenlo ustedes:")
print("  - cada regla esta escrita como implicacion y su argumento en el informe es correcto;")
print("  - cada frase del narrador explica un porque, en segunda persona;")
print("  - la pelicula suena al abrirla con doble clic;")
print("  - cualquiera del equipo puede explicar un evento al azar.")
