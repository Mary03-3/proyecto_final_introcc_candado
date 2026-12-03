# revisar_guion.py  ---  pasos 4 y 7: que dice el narrador y en que momento
# Uso:  python3 semana4/revisar_guion.py MUNDO
#
# Lee equipo/guion.py y, para cada linea, muestra el evento de la pelicula en
# el que va a sonar, para que comprueben que la frase habla de lo que pasa ahi.
# Tambien revisa que cada linea tenga su audio en equipo/voces/.
import os
import sys
from comun import abrir, RAIZ
from peliculas import capitulos, cargar_guion, EN_PANTALLA

mundo, nombre = abrir(sys.argv)
guion = cargar_guion()
caps = capitulos(mundo, nombre, guion.NIVEL)
VOCES = os.path.join(RAIZ, "equipo", "voces")
problemas = []
con_voz = 0
print("Guion de %s, nivel %d: %d lineas." % (nombre, guion.NIVEL, len(guion.GUION)))
for (k, evento, frase) in guion.GUION:
    print()
    if not (1 <= k <= 3):
        problemas.append("La linea (%s, %s) nombra el capitulo %s; la pelicula tiene 3." % (k, evento, k))
        continue
    titulo, eventos, total = caps[k - 1]
    if evento == 0:
        momento = "comienza el capitulo"
    elif 1 <= evento <= len(eventos):
        _, tipo, nota, pila = eventos[evento - 1]
        momento = "%s %s" % (EN_PANTALLA[tipo], nota)
    else:
        problemas.append("La linea (%d, %d) nombra el evento %d; el capitulo %d muestra %d."
                         % (k, evento, evento, k, len(eventos)))
        continue
    audio = ""
    for ext in (".mp3", ".wav", ".m4a", ".ogg"):
        if os.path.exists(os.path.join(VOCES, "g%d_e%03d%s" % (k, evento, ext))):
            audio = "g%d_e%03d%s" % (k, evento, ext)
    if audio:
        con_voz = con_voz + 1
    print("  capitulo %d, evento %d: %s" % (k, evento, momento))
    print("  narrador: %s" % frase)
    print("  audio:    %s" % (audio or "FALTA (g%d_e%03d.mp3)" % (k, evento)))
    palabras = len(frase.split())
    if palabras > 30:
        problemas.append("La linea (%d, %d) tiene %d palabras; mas de 30 detienen mucho la pelicula." % (k, evento, palabras))
print()
if not 8 <= len(guion.GUION) <= 12:
    problemas.append("El guion tiene %d lineas; deben ser entre 8 y 12." % len(guion.GUION))
for p in problemas:
    print("OJO:", p)
print("%d de %d lineas tienen audio." % (con_voz, len(guion.GUION)))
