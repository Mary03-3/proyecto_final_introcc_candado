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


**Hipótesis común a las reglas 3a y 3b.** Supongamos que la combinación actual
(con la decisión ya tomada) se puede completar hasta una clave que cumple todas
las pistas. Entonces, para cada intento, esa clave produce exactamente las luces
verdes y amarillas que el intento indica. Cada regla muestra que, bajo esa
hipótesis, ocurriría algo imposible; por tanto la hipótesis es falsa y la rama
se puede descartar.

**Hecho previo: cada luz la produce una rueda.** Como la clave no repite dígitos,
cada rueda de la clave se compara por separado con el intento y produce a lo sumo
una luz: verde si su dígito coincide con el del intento en esa misma rueda,
amarilla si su dígito está en el intento pero en otra rueda, y ninguna si no
está. La luz de una rueda depende solo de su propio dígito, no de las demás
ruedas.

---

**Regla 3.** Si a un intento ya le sobran luces verdes o amarillas, entonces se descarta.

Por qué es verdadera:
Las luces de las ruedas ya puestas no cambian cuando se ponen las demás
(hecho previo). Las ruedas que faltan solo pueden añadir luces, nunca quitarlas.
Si las ruedas ya puestas aportan más verdes (o más amarillas) de las que exige
el intento, la clave completa tendrá al menos esa cantidad, y no coincidirá con
las luces del intento. Contradice la hipótesis.

---

**Regla 4.** Si a un intento le faltan más luces de las que caben en las ruedas
libres y los dígitos disponibles, entonces se descarta.

Por qué es verdadera:
Bajo la hipótesis, las luces que le faltan al intento (verdes y amarillas) las
deben producir las ruedas libres, y cada una la produce una rueda (hecho previo).
Veamos tres límites:

1. **Ruedas libres.** Cada rueda libre produce a lo sumo una luz, así que no
   pueden faltar más luces que ruedas libres.

2. **Dígitos disponibles.** Una luz solo la produce un dígito de la clave que
   esté en el intento. Ese dígito no puede estar ya en la clave (no se repite)
   ni pertenecer a un intento sin luces, porque un intento sin luces no comparte
   ningún dígito con la clave. Como cada dígito produce a lo sumo una luz, no
   pueden faltar más luces que dígitos disponibles del intento.

3. **Verdes por posición.** Un verde en la rueda libre j exige poner allí
   exactamente el dígito intento[j], y eso solo es posible si ese dígito está
   disponible (condición del punto 2). Entonces los verdes que aún pueden
   encenderse son, como máximo, las ruedas libres j cuyo intento[j] está
   disponible. No pueden faltar más verdes que esa cantidad.

Si falta más de lo que permite cualquiera de los tres límites, ninguna
continuación puede producir las luces del intento. Contradice la hipótesis.

---

**Por qué ninguna regla elimina soluciones válidas.** Cada regla solo devuelve
verdadero cuando la hipótesis lleva a una contradicción, es decir, cuando
completar la clave es imposible. En la duda devuelven falso y no se poda.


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
