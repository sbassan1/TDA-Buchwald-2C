"""
1- DIVISIÓN Y CONQUISTA.
Se tiene una lista de N votos para elegir al próximo presidente de un club de fútbol.
Según el estatuto, para ser elegido presidente, debe obtener MÁS de la mitad de los votos
(No alcanza con tener la mitad). Realizar un algoritmo de DyC que lea la lista de votos
y diga el nombre del ganador (o que nadie alcanzó los votos necesarios). No se permite
ordenar la lista ni utilizar diccionarios. Indicar la complejidad del algoritmo desarrollado.
"""


def elegir_presidente(votos):
    n = len(votos)

    if n == 0:
        return None

    def rec(ini, fin):
        if ini == fin:
            return votos[ini], 1

        med = (ini + fin) // 2
        cand_izq, cant_izq = rec(ini, med)
        cand_der, cant_der = rec(med + 1, fin)

        if cand_izq == cand_der:
            return cand_izq, cant_izq + cant_der
        elif cant_izq > cant_der:
            return cand_izq, cant_izq - cant_der
        else:
            return cand_der, cant_der - cant_izq

    candidato, _ = rec(0, n - 1)

    cantidad = sum(1 for voto in votos if voto == candidato) # Sumamos los votos del candidato

    if cantidad > n // 2:
        return candidato
    return None


# ==============================================================================


"""
3- PROGRAMACIÓN DINÁMICA.
Una conocida churrería de Necochea está organizando su trabajo para la próxima temporada.
Tiene una lista de 31 elementos con la ganancia que espera obtener si vende churros en la
playa cada día del mes de enero, del 1 al 31. Pero por las nuevas disposiciones municipales,
no puede vender churros más de dos días seguidos. (Por ejemplo, si vende churros el 2 y el 3
de enero, el 4 no puede vender).

Realizar un algoritmo de Programación Dinámica que determine la ganancia máxima que puede
obtener la churrería durante el mes de enero respetando la restricción municipal, e indique
qué días debe salir a vender. Indicar y justificar la complejidad temporal y espacial del
algoritmo desarrollado.
"""

'''
OPT()
OPT(i) = {
    g[0] ,                                       i = 0
    g[0] + g[1] ,                                i = 1
    max(g[0] + g[1], g[0] + g[2], g[1] + g[2]),  i = 2
    max(OPT(i-1), g[i] + dp[i-2], g[i] + g[i-1] + dp[i-3]), i > 2
}
'''


def planificar_churreria(ganancias):
    """
    Recibe una lista de n elementos con la ganancia esperada para cada día (1..n).
    Devuelve una tupla (ganancia_maxima, dias_elegidos) sin vender más de dos días seguidos.
    """
    n = len(ganancias)
    if n == 0:
        return 0, []
    if n == 1:
        return ganancias[0], [1]
    if n == 2:
        return ganancias[0] + ganancias[1], [1, 2]

    dp = [0] * n
    dp[0] = ganancias[0]
    dp[1] = ganancias[0] + ganancias[1]
    dp[2] = max(
        ganancias[0] + ganancias[1],  # días 0 y 1
        ganancias[0] + ganancias[2],  # días 0 y 2
        ganancias[1] + ganancias[2],  # días 1 y 2
    )

    for i in range(3, n):
        dp[i] = max(
            dp[i - 1],                                      # no vendo en i
            ganancias[i] + dp[i - 2],                       # vendo en i, no en i-1
            ganancias[i] + ganancias[i - 1] + dp[i - 3],    # vendo en i e i-1, no en i-2
        )

    return dp[n - 1], reconstruccion(ganancias, dp)


def reconstruccion(ganancias, dp):
    i = len(ganancias) - 1
    sol = []

    while i >= 3:
        if dp[i] == dp[i - 1]:
            i -= 1
        elif dp[i] == ganancias[i] + dp[i - 2]:
            sol.append(i + 1)
            i -= 2
        else:  # dp[i] == ganancias[i] + ganancias[i - 1] + dp[i - 3]
            sol.append(i + 1)
            sol.append(i)
            i -= 3

    # Casos base restantes (i en {0, 1, 2})
    if i == 2:
        if dp[2] == ganancias[0] + ganancias[1]:
            sol.extend([2, 1])
        elif dp[2] == ganancias[0] + ganancias[2]:
            sol.extend([3, 1])
        else:
            sol.extend([3, 2])
    elif i == 1:
        sol.extend([2, 1])
    elif i == 0:
        sol.append(1)

    sol.reverse()
    return sol
