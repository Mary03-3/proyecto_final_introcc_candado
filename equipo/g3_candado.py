# g3_candado.py  ---  generacion 3 del equipo
#
# Por ahora es una copia exacta de la generacion 2. En la semana 3 le
# agregan las reglas de su mundo, cada una escrita aqui como implicacion:
#   Regla 1. Si ..., entonces ...


# ----------------------------------------------------------------- las reglas
# Cada regla recibe el estado y una decision que TODAVIA NO se ha tomado.
# Devuelve True solo si puede asegurar que esa decision no lleva a ninguna
# solucion. Si no esta segura, devuelve False: en la duda, no se poda.
# La primera linea del docstring es la frase que sale en la pelicula.


def regla_1(mundo, caso, estado, decision):
    """Regla 1: Si la decision tiene al menos un digito de el intento el cual no tiene ninguna luz, entonces se descarta"""
    digito = decision[1]
    for intento in caso["intentos"]:
        if intento[1] == 0 and intento[2] == 0:
            if digito in intento[0]:
                return True
    return False

def regla_2(mundo, caso, estado, decision):
    """Regla 2: Digitos repetidos. """
    digito = decision[1]
    if digito in estado["clave"]:
        return True
    return False

def regla_3(mundo, caso, estado, decision):
    """Regla 3: Tropiezos amarillos"""
    pass

REGLAS = [regla_1, regla_2]          # las reglas que usa el agente; para apagar una, quitenla de esta lista

def descartada(mundo, caso, estado, decision):
    """El texto de la primera regla que descarta la decision, o "" si ninguna la descarta."""
    for regla in REGLAS:
        if regla(mundo, caso, estado, decision):
            return regla.__doc__.strip().split("\n")[0]
    return ""


# ----------------------------------------------------------------- la busqueda (la de la generacion 2, con las reglas)
def resolver(mundo, caso, bit):
    """Busca todas las soluciones del caso. Devuelve cuantas hallo."""
    return buscar(mundo, caso, mundo.inicio(caso), bit)


def buscar(mundo, caso, estado, bit):
    if mundo.completo(caso, estado):                       # caso base: todo decidido y nada roto
        bit.registrar("solucion", estado, mundo.respuesta(caso, estado))
        return 1
    total = 0
    for decision in mundo.opciones(caso, estado):
        regla = descartada(mundo, caso, estado, decision)
        if regla != "":                                    # una regla asegura que por ahi no hay solucion
            bit.registrar("podar", estado, regla)
            continue
        nuevo = mundo.aplicar(caso, estado, decision)
        falla = mundo.viola(caso, nuevo)
        if falla == "":
            bit.registrar("avanzar", nuevo, mundo.decir(caso, decision))
            total = total + buscar(mundo, caso, nuevo, bit)
            bit.registrar("retroceder", estado)            # el hilo: volver a donde estaba
        else:
            bit.registrar("rechazar", nuevo, falla)
    return total
