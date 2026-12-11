"""
Ejercicio 4:
Una empresa dispone de una secuencia de n espacios consecutivos para colocar publicidad en un programa televisivo. Cada espacio tiene un valor v_i que representa cuánto beneficio genera ocuparlo. La empresa tiene que ir seleccionando espacios, pero existe una restricción: en cada momento solamente puede seleccionar uno de los dos espacios actualmente disponibles en los extremos del segmento que queda libre (el programa quiere evitar lo más posible una eventual fragmentación porque hayan publicidades en cualquier momento).

Sin embargo, después de cada elección, el competidor puede bloquear uno de los dos espacios extremos restantes
(restantes luego de la decisión de nuestra empresa de interés). El competidor utiliza la siguiente estrategia: Entre los dos espacios extremos disponibles, bloquea siempre el que tenga mayor valor.

Implementar un algoritmo de programación dinámica que permita obtener la máxima ganancia para la empresa. No es necesario implementar el algoritmo que reconstruya la solución, únicamente devolver cuánto es dicha ganancia máxima. Indicar y justificar la complejidad del algoritmo.
"""

"""
Solo "nosotros" como programa podemos elegir el primer spot, luego la maquina eligira el spot maximo entre los extremos 'bloqueando' el lugar, forzandonos a elegir luego el spot siguiente de un lado o el otro.

Por lo tanto si tomamos el lado izquierdo, elegimos el siguiente spot entre: El extremo derecho, ó el extremo izquierdo - 1. Si la competencia elije el derecho elegimos entre el extremo izquierdo, ó el extremo derecho + 1.

Mi idea es guardar en mem dos valores, izq, der: El valor i es el valor inicial de i. Luego izq y der son los extremos que elige

Tenemos OPT(l,r) = {
    OPT(l,r) = 0                        : Si l > r, (No hay espacios disponibles),
    OPT(l, l) = v[l]                    : Queda un único espacio, la empresa lo toma
    OPT(l, l+1) = max(v[l], v[l+1])     : Quedan dos espacios: la empresa elige el mayor y el competidor bloquea el restante.
    
    OPT(l, r) = max(v[l] + G_izq(l, r), v[r] + G_der(l, r)), caso general, al menos tres casos posibles donde la empresa competidora eligira conforme a cual es el extremo más grande.
}

- Si la empresa competidora elije el extremo izquierda
G_izq(l,r) = { 
    OPT(l+2,r)      : Si v[l+1] >= v[r], # Si el
    OPT(l+1,r-1)    : Si v[l+1] < v[r]
}

- Si la empresa competidora elije el extremo derecho
G_der(l,r) = {
    OPT(l+1,r-1)    : Si v[l] >= v[r-1],
    OPT(l,r-2)    : Si v[l] < v[r-1]
}

"""

def maxima_ganancia(v):
    n = len(v)
    if n == 0:
        return 0

    # dp[l][r] = máxima ganancia para el segmento v[l..r]
    dp = [[0] * n for _ in range(n)]

    # Longitud 1
    for i in range(n):
        dp[i][i] = v[i]

    # Longitud 2
    for i in range(n - 1):
        dp[i][i + 1] = max(v[i], v[i + 1])

    # Longitudes >= 3
    for largo in range(3, n + 1):
        for l in range(0, n - largo + 1):
            r = l + largo - 1

            # Opción 1: la empresa elige el extremo izquierdo v[l]
            if v[l + 1] >= v[r]:
                # El competidor bloquea l+1
                despues_izq = dp[l + 2][r]
            else:
                # El competidor bloquea r
                despues_izq = dp[l + 1][r - 1]

            opcion_izq = v[l] + despues_izq

            # Opción 2: la empresa elige el extremo derecho v[r]
            if v[l] >= v[r - 1]:
                # El competidor bloquea l
                despues_der = dp[l + 1][r - 1]
            else:
                # El competidor bloquea r-1
                despues_der = dp[l][r - 2]

            opcion_der = v[r] + despues_der

            dp[l][r] = max(opcion_izq, opcion_der)

    return dp[0][n - 1]