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
    """Regla 1: Digito en pista sin luces"""
    rueda, digito = decision
    for intento, verdes, amarillas in caso["intentos"]:
        if verdes == 0 and amarillas == 0 and digito in intento: #Si la decision propone un digito de una pista la cual no tiene ninguna luz 
            return True #Se descarta
        if verdes == 0 and digito == intento[rueda]: #propone el digito de la rueda n de una pista sin luces verdes para la rueda n
            return True #Se descarta
    return False

def regla_2(mundo, caso, estado, decision):
    """Regla 2: Digitos repetidos."""
    return decision[1] in estado["clave"]

def regla_3(mundo, caso, estado, decision):
    """Regla 3: Si a un intento ya le sobran luces verdes o amarillas, entonces se descarta"""
    nuevo = mundo.aplicar(caso, estado, decision)
    clave = nuevo["clave"]

    for pista in caso["intentos"]:
        intento = pista[0]
        verdes = pista[1]
        amarillas = pista[2]
        v_actual, a_actual = mundo.cuentas(caso, pista, clave)

        # las luces ya encendidas no se apagan: si hay de más, no hay vuelta atrás
        if v_actual > verdes:
            return True
        if a_actual > amarillas:
            return True
    return False


def regla_4(mundo, caso, estado, decision):
    """Regla 4: Si a un intento le faltan más luces de las que caben en las ruedas libres y los dígitos disponibles, entonces se descarta"""
    nuevo = mundo.aplicar(caso, estado, decision)
    clave = nuevo["clave"]
    faltan = caso["ruedas"] - len(clave)

    tachados = []
    for pista in caso["intentos"]:
        if pista[1] == 0 and pista[2] == 0:
            for digito in pista[0]:
                if digito not in tachados:
                    tachados.append(digito)

    for pista in caso["intentos"]:
        intento = pista[0]
        v_actual, a_actual = mundo.cuentas(caso, pista, clave)
        faltan_verdes = pista[1] - v_actual
        luces_que_faltan = faltan_verdes + (pista[2] - a_actual)

        d_disponibles = []
        for digito in intento:
            if digito not in clave and digito not in tachados and digito not in d_disponibles:
                d_disponibles.append(digito)

        if luces_que_faltan > faltan:
            return True
        if luces_que_faltan > len(d_disponibles):
            return True

        verdes_posibles = 0
        for j in range(len(clave), caso["ruedas"]):
            if intento[j] in d_disponibles:
                verdes_posibles = verdes_posibles + 1
        if faltan_verdes > verdes_posibles:
            return True
    return False
  
REGLAS = [regla_1, regla_2, regla_3, regla_4]          # las reglas que usa el agente; para apagar una, quitenla de esta lista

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
