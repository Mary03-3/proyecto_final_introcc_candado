# g3_candado.py  ---  generacion 3 del equipo
#
# Por ahora es una copia exacta de la generacion 2. En la semana 3 le
# agregan las reglas de su mundo, cada una escrita aqui como implicacion:
#   Regla 1. Si ..., entonces ...


def resolver(mundo, caso, bit):
    """Busca todas las soluciones del caso. Devuelve cuantas hallo."""
    return buscar(mundo, caso, mundo.inicio(caso), bit)


def buscar(mundo, caso, estado, bit):
    if mundo.completo(caso, estado):                       # caso base: todo decidido y nada roto
        bit.registrar("solucion", estado, mundo.respuesta(caso, estado))
        return 1
    total = 0
    for decision in mundo.opciones(caso, estado):
        nuevo = mundo.aplicar(caso, estado, decision)
        falla = mundo.viola(caso, nuevo)
        if falla == "":
            bit.registrar("avanzar", nuevo, mundo.decir(caso, decision))
            total = total + buscar(mundo, caso, nuevo, bit)
            bit.registrar("retroceder", estado)            # el hilo: volver a donde estaba
        else:
            bit.registrar("rechazar", nuevo, falla)
    return total
