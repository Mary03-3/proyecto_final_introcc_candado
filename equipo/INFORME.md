# Informe del equipo: candado

Integrantes: 
Sergio Andrés García Castaño
Mariana Osorio Gutiérrez
Daniel Enrique Bautista B

## 1. El mundo

Qué es un estado, qué es una decisión y qué reglas tiene el mundo.

estado: combinacion actual 
decision: una de las combinaciones posibles dentro de opciones. contiene la rueda y el digito que esta toma en esa decision

## 2. El árbol a mano

![Árbol del nivel 1](arbol_nivel1_a.jpg)
![Árbol del nivel 1](arbol_nivel1_b.jpg)
![Árbol del nivel 1](arbol_nivel1_c.jpg)

Nodos sin contar la raíz: . Pasos de la generación 2 en el nivel 1: .

## 3. Las reglas

**Regla 1.** Si la decisión propone un digito que pertenece a algun intento sin luces o sin luz verde, se descarta.

Por qué es verdadera: 
Las combinaciones que no encienden ninguna luz nos indican que ninguno de sus digitos se encuentra dentro de la clave. No tiene sentido explorar las ramas en los cuales se encuentren. Asi mismo, si el digito propuesto en la rueda n se encuentra tambien en la rueda n de algun intento sin luces verdes, tenemos la certeza de que esta mal ubicado de cualquier manera, pues no existe la posibilidad de que este bien ubicado.

**Regla 2.** Si la decisión tiene por digito uno que ya se encuentra en la en la combinación actual, entonces se descarta.

Por qué es verdadera:
La solución nunca repite digitos.

**Regla 3.** Si a una combinacion le sobran luces respecto a la comparacion de un intento con la clave, o le faltan mas lucesde las que las ruedas o digitos disponibles pueden dar, entonces se decarta

Por qué es verdadera:
Supongamos que la combinación actual (con la decisión ya tomada) se puede completar hasta una clave que cumple todas las pistas. Para cada pista, esa clave tendría exactamente las luces verdes y amarillas que la pista indica. Veamos qué debe cumplirse entonces:

1. Las luces que aportan las ruedas ya puestas no cambian al poner las demás, porque cada rueda se compara por separado con el intento. Por tanto, si la combinación actual ya tiene más luces verdes o amarillas de las que exige la pista, ninguna clave que la extienda puede cumplir esa pista.

2. Las luces que faltan deben aportarlas las ruedas libres. Cada rueda aporta como máximo una luz, así que no pueden faltar más luces que ruedas libres. Además, como la clave no repite dígitos, cada dígito aporta una sola luz, y solo pueden hacerlo los dígitos del intento que aún no están en la clave y que no pertenecen a un intento sin luces (esos no están en la clave como mencionamos en la regla 1). Por tanto, no pueden faltar más luces que dígitos disponibles.

3. Un verde en la rueda libre j exige poner allí el dígito intento[j], lo cual solo es posible si ese dígito está disponible. Si faltan más verdes que ruedas libres con esa condición, no hay forma de encenderlos.

Si alguna de estas condiciones se incumple, ninguna continuación puede cumplir la pista, y por tanto no existe una solución por esa rama. Como solo se descarta cuando es imposible completar la clave, la regla no elimina soluciones válidas.


## 4. La tabla

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Deduce | Poda |
|:----:|:-----------|-----------:|------:|----------:|-------:|-----:|
| 1 | Generación 1 · a ciegas   | 1 |    258 |   215 | 0 |   0 |
| 1 | Generación 2 · con hilo   | 1 |      8 |    40 | 0 |   0 |
| 1 | Generación 3 · iluminado  | 1 |      8 |     0 | 0 |  40 |
| 2 | Generación 1 · a ciegas   | 1 |   1110 |   999 | 0 |   0 |
| 2 | Generación 2 · con hilo   | 1 |     36 |   324 | 0 |   0 |
| 2 | Generación 3 · iluminado  | 1 |     11 |     0 | 0 |  99 |
| 3 | Generación 1 · a ciegas   | 1 |  11110 |  9999 | 0 |   0 |
| 3 | Generación 2 · con hilo   | 1 |     67 |   603 | 0 |   0 |
| 3 | Generación 3 · iluminado  | 1 |     41 |     0 | 0 | 369 |
| 4 | Generación 1 · a ciegas   | 1 | 111110 | 99999 | 0 |   0 |
| 4 | Generación 2 · con hilo   | 1 |     67 |   603 | 0 |   0 |
| 4 | Generación 3 · iluminado  | 1 |     21 |     0 | 0 | 189 |

Los numeros nos permiten ver el desempeño de cada generación, viendo la cantidad de pasos requeridos para encontrar la solución, tropiezos, deducciones y podas en cada nivel.

## 5. Lo que salió mal

Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.

### Regla Existosa pero Tramposa

En un principio estabamos buscando las reglas que se encargaran de los casos de luces amarillas, y dado a las preguntas de referencia del final de la semana 3, decidimos buscar una regla relacionada con la funcion cuentas-
Acabamos creando una regla aprovechando la estructura misma de la función cuentas:
cuentas(caso, pista, clave) utilizandola de la siguiente forma: cuentas(caso, (caso["clave"],3,0), combinacion_actual)
de este modo nos permitia comparar la combinacion actual con la clave de manera directa, continuando unicamente cuando la cantidad de luces verdes de la comparacion era equivalente a la cantidad de ruedas con un digito definido, reduciendo los pasos a la cantidad de ruedas a girar. 

tabla de evidencia de nuestra pequeña triquiñuela: 

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Deduce | Poda |
|:----:|:-----------|-----------:|------:|----------:|-------:|-----:|
| 1 | Generación 1 · a ciegas      | 1 |    258 |   215 | 0 |   0 |
| 1 | Generación 2 · con hilo      | 1 |      8 |    40 | 0 |   0 |
| 1 | Generación 3 · con precaución | 1 |      3 |     0 | 0 |  15 |
| 2 | Generación 1 · a ciegas      | 1 |   1110 |   999 | 0 |   0 |
| 2 | Generación 2 · con hilo      | 1 |     36 |   324 | 0 |   0 |
| 2 | Generación 3 · con precaución | 1 |      3 |     0 | 0 |  27 |
| 3 | Generación 1 · a ciegas      | 1 |  11110 |  9999 | 0 |   0 |
| 3 | Generación 2 · con hilo      | 1 |     67 |   603 | 0 |   0 |
| 3 | Generación 3 · con precaución | 1 |      4 |     0 | 0 |  36 |
| 4 | Generación 1 · a ciegas      | 1 | 111110 | 99999 | 0 |   0 |
| 4 | Generación 2 · con hilo      | 1 |     67 |   603 | 0 |   0 |
| 4 | Generación 3 · con precaución | 1 |      5 |     0 | 0 |  45 |

Dimos eventualmente con que esto aplicaba como un ejercicio de poda, si no simplemente como un aprovechamiento de los metodos propuestos por proyecto y que no era valido en consecuencia. Asi que la descartamos.
