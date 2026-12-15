
"""
Se administra la colocación de carteles publicitarios a lo largo de una autopista de M millas. Las posibles ubicaciones para los carteles están dadas por puntos x_1, x_2, ..., x_n de [0, M]$ (expresados en millas desde el inicio de la autopista). Si se coloca un cartel en la ubicación x_i, se obtiene un ingreso de r_i > 0. Las regulaciones del departamento de transporte exigen que no se coloquen dos carteles a una distancia menor o igual a 5 millas entre sí. Diseñar un algoritmo dinámico que determine el ingreso total máximo que se puede obtener respetando la restricción de distancia.
"""

'''
OPT(i) = {
    OPT(0) = 0
    OPT(i) = max( OPT(i-1),  r_i + OPT(prev(i)) )
}
'''


def max_billboard_revenue(M, x, r):
    n = len(x)
    if n == 0:
        return 0.0, []

    # Carteles[0] son las distancias, [1] son los precios
    carteles = sorted(zip(x, r), key=lambda t: t[0])

    prev = [-1] * n
    k = -1
    for i in range(n):
        # Si k + 1 < i y la distancia de los carteles 
        while k + 1 < i and carteles[i][0] - carteles[k + 1][0] > 5:
            k += 1
        prev[i] = k


    dp = [0.0] * (n + 1)
    
    for i in range(1, n + 1):
        idx = i - 1
        no_tomar = dp[i - 1]
        tomar = carteles[idx][1] + dp[prev[idx] + 1]
        dp[i] = max(no_tomar, tomar)

    return dp[n], reconstruccion(dp,prev)


def reconstruccion(dp,prev):
    n = len(prev)
    sol = []
    i = n
    while i > 0:
        idx = i - 1
        if dp[i] > dp[i - 1]:
            sol.append(idx)
            i = prev[idx] + 1
        else:
            i -= 1

    return sol.reverse()

"""
Dada una secuencia genética objetivo A de longitud m y una librería L = {B_1, B_2, ..., B_k} de secuencias cortas (cada una de longitud a lo sumo n), se desea encontrar una secuencia formada por la concatenación de cadenas pertenientes a L (permitiendo repeticiones) cuyo costo de alineamiento con respecto a A sea mínimo. Se asume dada una función c(t, j) que devuelve el costo del mejor alineamiento entre la subcadena $A[t..j]$ y cualquier cadena individual de la librería $L$.
"""


def min_alignment_cost(A, c, max_len):
    """
    Devuelve (costo_minimo, bloques).
    Cada bloque es (inicio, fin) half-open tal que A[inicio:fin]
    se alinea con una cadena de la librería.
    """
    m = len(A)
    INF = float("inf")

    dp = [INF] * (m + 1)
    parent = [-1] * (m + 1)
    dp[0] = 0.0

    for j in range(1, m + 1):
        # t es el inicio del último bloque A[t:j]
        t_min = 0 if max_len is None else max(0, j - max_len)

        for t in range(t_min, j):
            costo_bloque = c(t, j)          # alinea A[t:j]
            candidato = dp[t] + costo_bloque

            if candidato < dp[j]:
                dp[j] = candidato
                parent[j] = t

    return dp[m], reconstruccion(m, parent)

def reconstruccion(m, parent):
    # Reconstrucción de bloques
    bloques = []
    j = m
    while j > 0:
        t = parent[j]
        bloques.append((t, j))
        j = t

    bloques.reverse()
    return bloques
