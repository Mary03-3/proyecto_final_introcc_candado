# Informe del equipo: candado

Integrantes: 
Sergio Andrés García Castaño
Mariana Osorio Gutiérrez
Daniel Enrique Bautista B

## 1. El mundo

Qué es un estado, qué es una decisión y qué reglas tiene el mundo.
estado: combinacion actual 
decision: combinacion posible dentro de las opciones
## 2. El árbol a mano

![Árbol del nivel 1](arbol_nivel1_a.jpg)
![Árbol del nivel 1](arbol_nivel1_b.jpg)
![Árbol del nivel 1](arbol_nivel1_c.jpg)

Nodos sin contar la raíz: . Pasos de la generación 2 en el nivel 1: .

## 3. Las reglas

**Regla 1.** Si la decisión tiene almenos un digito de el intento el cual no tiene ninguna luz, entonces se descarta.

Por qué es verdadera: 
Las combinaciones que no encienden ninguna luz nos indican que ninguno de sus digitos se encuentra dentro de la clave. No tiene sentido explorar las ramas en los cuales se encuentren.

**Regla 2.** Si la decisión tiene por digito uno que ya se encuentra en la en la combinación actual, entonces se descarta.

Por qué es verdadera:
La solución nunca repite digitos.
## 4. La tabla

nivel  generacion                   soluciones    pasos  tropiezos   deduce   poda

1      Generación 1 · a ciegas               1      258        215        0      0

1      Generación 2 · con hilo               1        8         40        0      0

1      Generación 3 · sin nombre             1        8          5        0     35

2      Generación 1 · a ciegas               1     1110        999        0      0

2      Generación 2 · con hilo               1       36        324        0      0

2      Generación 3 · sin nombre             1       36        151        0    173

3      Generación 1 · a ciegas               1    11110       9999        0      0

3      Generación 2 · con hilo               1       67        603        0      0

3      Generación 3 · sin nombre             1       67        176        0    427

4      Generación 1 · a ciegas               1   111110      99999        0      0

4      Generación 2 · con hilo               1       67        603        0      0

4      Generación 3 · sin nombre             1       67         73        0    530

(Peguen aquí equipo/tabla.txt y escriban qué muestran los números.)

## 5. Lo que salió mal

Un error real del equipo, cómo lo detectaron y cómo lo corrigieron.
