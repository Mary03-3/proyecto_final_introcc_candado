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
    """Regla 3: Luces sobrantes o inalcanzables"""
    nuevo = mundo.aplicar(caso, estado, decision)
    clave = nuevo["clave"]
    faltan = caso["ruedas"] - len(clave)

    tachados = set()                          
    for intento, verdes, amarillas in caso["intentos"]:
        if verdes == 0 and amarillas == 0:
            tachados |= set(intento)

    for pista in caso["intentos"]:
        intento, verdes, amarillas = pista
        v_actual, a_actual = mundo.cuentas(caso, pista, clave)
    
        #ya sobran luces
        if v_actual > verdes or a_actual > amarillas:
            return True
        
        faltan_verdes, faltan_amarillas = verdes - v_actual, amarillas - a_actual

        #No hay digitos disponibles suficientes o no hay ruedas suficientes para las luces que faltan
        d_disponibles = set(intento) - set(clave) - tachados
        if faltan_verdes + faltan_amarillas > len(d_disponibles) or faltan_verdes + faltan_amarillas > faltan :
            return True

        #verdes: solo cuentan ruedas libres cuyo dígito del intento este disponible
        verdes_posibles = 0
        for j in range(len(clave), caso["ruedas"]):
            if intento[j] in d_disponibles:
                verdes_posibles += 1
        if faltan_verdes > verdes_posibles:
            return True
    return False
  
REGLAS = [regla_1, regla_2, regla_3]          # las reglas que usa el agente; para apagar una, quitenla de esta lista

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
