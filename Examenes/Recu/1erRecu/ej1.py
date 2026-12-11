
"""
Nota del profesor de ayuda:
Ejercicio 1: El algoritmo de selección que vemos en randomizados, casi sin cambiarle una coma (más allá que ese es general para el k-ésimo, y acá queremos el de la mitad). Si alguien necesita revisar algo particular de este, puede preguntar.

* Pensamiento propio de alumno:
No tengo mucha nocion de cual ej es ese, creo que puede ser este 'Si le preguntamos a ChatGPT o Gemini qué es un algoritmo de tipo Sherwood (otro nombre para Las Vegas), Este nos responde con un texto similar a “The Sherwood algorithm, specifically in the context of binary search, is a randomized approach that introduces randomness to the selection of the middle element during each step. This contrast with the standard binary search algorithm, which always chooses the middle index based on (first + last) / 2. The Sherwood algorithm uses first + rand.randInt(last - first + 1) to introduce randomness. This modification helps to mitigate the worst-case performance of binary search”.' o este '
Explicar detalladamente por qué elegimos un pivote de forma aleatoria para Quicksort. ¿Cuál es la complejidad esperada para el algoritmo? Justificar (no es necesario entrar en demostraciones utilizando probabilidad y estadística, pero esperamos una noción) Sin saber nada de las posiciones que QuickSort va a elegir como pivote, ¿Cómo podría forzar el usuario que el algoritmo demore más tiempo que el esperado?'
"""


"""
Ejercicio 1:
Para un conjunto/secuencia de números S = {a_1, a_2, ..., a_n}, la Mediana es aquel valor que estaría en la
posición del medio si el conjunto de números estuviera ordenado. En caso de que la cantidad de elementos sea
par, se considerará como mediana el elemento que ocupa la posición central inferior. Implementar un algoritmo
que, por división y conquista, obtenga la mediana de una lista desordenada en tiempo esperado lineal.
Justificar, explicando, por qué el algoritmo implementado es, en efecto, lineal.
"""


import random


def partir(S, izquierda, derecha, indice_pivote):
    pivote = S[indice_pivote]
    S[indice_pivote], S[derecha] = S[derecha], S[indice_pivote]

    posicion = izquierda
    for i in range(izquierda, derecha):
        if S[i] < pivote:
            S[posicion], S[i] = S[i], S[posicion]
            posicion += 1

    S[posicion], S[derecha] = S[derecha], S[posicion]
    return posicion


def seleccion_aleatoria(S, izquierda, derecha, k):
    if izquierda == derecha:
        return S[izquierda]

    indice_pivote = random.randint(izquierda, derecha)
    posicion = partir(S, izquierda, derecha, indice_pivote)

    cantidad_izquierda = posicion - izquierda

    if k == cantidad_izquierda:
        return S[posicion]
    if k < cantidad_izquierda:
        return seleccion_aleatoria(S, izquierda, posicion - 1, k)

    return seleccion_aleatoria(
        S,
        posicion + 1,
        derecha,
        k - cantidad_izquierda - 1,
    )


def mediana_lineal(S):
    n = len(S)
    if n == 0:
        return -1

    k = (n - 1) // 2
    return seleccion_aleatoria(S, 0, n - 1, k)

