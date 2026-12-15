

"""
Ej 1:
Se da un arreglo A de n entradas con valores numéricos distintos que es unimodal: existe un índice p entre 1 y n tal que los valores en las entradas del arreglo aumentan hasta la posición p y luego disminuyen durante el resto del arreglo hasta la posición n. Se desea encontrar la entrada pico p leyendo a lo sumo O(log n)$ entradas de A.
"""

# `A`: `list[int | float]` - Arreglo unimodal de números reales o enteros distintos.

def buscar_pico_unimodal(A: list[int | float]) -> int:
    return ej1_rec(A, 0, len(A))

def ej1_rec (A, inicio, fin):
    
    # Encontramos el pico
    if inicio == fin:
        return inicio
    
    med = (inicio+fin) // 2
    
    # Encontramos el pico
    if A[med] > A[med-1] and A[med] > A[med+1]:
        return med
    
    if A[med-1] < A[med] < A[med+1]:
        return ej1_rec(A, med + 1, fin)
    else:
        return ej1_rec(A, inicio, med-1)
    

"""
Ej2
Se dispone de una secuencia de precios p(1), p(2),..., p(n) de una acción en n días consecutivos. Se desea comprar 1.000 acciones en un día i y venderlas todas en un día posterior j > i para maximizar la ganancia obtenida p(j) - p(i). Diseña un algoritmo de División y Conquista con tiempo de ejecución O(n log n) que determine los días óptimos i y j.
"""

def maximo_beneficio_acciones(precios: list[float]) -> tuple[int, int, float]:
    """
    Determina los días (i, j) con i < j que maximizan la ganancia (precios[j] - precios[i]).
    Retorna una tupla (dia_compra, dia_venta, ganancia_maxima).
    Complejidad de tiempo esperada: O(n log n)
    """
    
    def rec(ini, fin):
        if ini == fin:
            return (precios[ini], precios[ini], 0.0)
        
        med = (ini + fin) // 2
        
        
        min_izq, max_izq, ganancia_izq = rec(ini, med)
        min_der, max_der, ganancia_der = rec(med + 1, fin)
    
        ganancia_entre_mit = max_der - min_izq
        
        if ganancia_izq >= ganancia_der and ganancia_izq >= ganancia_entre_mit:
            best_profit = ganancia_izq
        elif ganancia_der >= ganancia_izq and ganancia_der >= ganancia_entre_mit:
            best_profit = ganancia_der
        else:
            best_profit = ganancia_entre_mit
            
        return (min(min_izq, min_der), max(max_izq, max_der), best_profit)

    return rec(0, len(precios))


"""
Se tienen dos bases de datos independientes, cada una con n valores numéricos ordenados (totalizando 2n valores distintos). Las bases de datos solo se pueden consultar mediante operaciones que retornan el k-ésimo menor elemento de dicha base de datos en tiempo O(1). Diseña un algoritmo para encontrar la mediana global del conjunto de 2n valores (el n-ésimo menor elemento) realizando a lo sumo O(log n) consultas a las bases de datos.
"""

from typing import Callable

def mediana_dos_bases_datos(db_a , db_b):
    """
    Encuentra la mediana del conjunto combinado de 2n elementos.
    Complejidad de tiempo esperada: O(log n) consultas
    """
    
    def rec(ini_a, fin_a, ini_b, fin_b):
        
        n = fin_a - ini_a + 1
        if n == 1 or n == 2:
            return min(db_a[ini_a], db_b[ini_b])
    
        # Buscamos las mitades de a y de b    
        med_a = (ini_a + fin_a) // 2
        med_b = (ini_b + fin_b) // 2
    
        
        # Encontramos la mediana
        if db_a[med_a] == db_b[med_b]:
            return db_a[med_a]
        
        # Si med a es menor al med b, entonces buscamos
        # en la mitad der del a, y en la mitad izq del b
        elif db_a[med_a] < db_b[med_b]:
            return rec(med_a, fin_a, ini_b, med_b)
        else:
            # Si med a es mayor al med b, entonces buscamos
            # en la mitad izq del a y en la mitad der del b
            return rec(ini_a, med_a, med_b, fin_b)
        
    return rec(db_a, db_b)


"""
Dada una secuencia de números distintos a_1, a_2,..., a_n, una *inversión significativa* es un par de índices i < j tal que a_i > 2*a_j. Diseñar un algoritmo O(n log n) para contar la cantidad total de inversiones significativas.
"""

def count_significant_inversions(arr):
    
    n = len(arr)
    
    def rec(ini, fin):
        
        # Caso base
        if ini == fin:
            return 0, [ini]
        
        mid = (ini + fin) // 2
        
        # Divido los problemas hasta el caso base
        conteo_izq, izq = rec(mid, fin)
        conteo_der, der = rec(ini, mid)
        
        # Cuento la inversion significativa
        conteo = 0
        i = 0
        
        # Por cada valor de j verifico si 
        for j in range(len(der)):
            while i < len(izq) and izq[i] <= 2* der[j]:
                i+=1
            conteo += len(izq) - i
            
        # TODO
        
"""
Se dispone de un conjunto de n tarjetas bancarias y de un dispositivo probador (equivalence tester) que indica si dos tarjetas corresponden a la misma cuenta. Determinar si existe un grupo de más de n/2 tarjetas equivalentes entre sí mediante a lo sumo O(n log n) llamadas al probador.
"""

def find_majority_card(cards, tester):
    n = len(cards)
    if n == 0:
        return None

    def helper(ini, fin):
        # Devuelve una tarjeta candidata a mayoría en cards[ini..fin], o None.
        if ini == fin:
            return cards[ini]

        med = (ini + fin) // 2
        cand_izq = helper(ini, med)
        cand_der = helper(med + 1, fin)

        # Si ambos candidatos son la misma tarjeta (y no None),
        # es mayoría en ambas mitades -> mayoría global.
        if cand_izq is not None and cand_der is not None and tester(cand_izq, cand_der):
            return cand_izq

        # Si no, contar cada candidato sobre el rango completo.
        total = fin - ini + 1
        # Prueba ambas cartas primero izq y luego der, para ver cual es
        # la que aparece mas de la mitad de las veces en el arreglo
        for cand in (cand_izq, cand_der):
            
            if cand is None:
                continue
            
            count = 0
            for i in range(ini, fin + 1):
                # Si la carta candidata es igual a la del indice i, se le agrega
                # Si no seguimos
                if tester(cards[i], cand):
                    count += 1
            if count > total // 2:
                return cand

        # Si ninguna tarjera era la mitad no hay tarjeta que cumpla
        return None

    return helper(0, n - 1)

