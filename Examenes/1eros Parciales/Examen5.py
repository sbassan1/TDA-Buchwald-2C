# ==============================================================================
# EJERCICIO 1 (División y Conquista)
# ==============================================================================
# Enunciado:
# Dado un número a y un entero n (no negativo) queremos calcular la suma de
# potencias S_n = 1 + a + a^2 + a^3 + ... + a^n. Sabemos además que, tomando
# k = floor(n / 2):
#   * Si n es par, entonces S_n = (1 + a + ... + a^k) + a^(k+1) * (1 + a + ... + a^k)
#   * Si n es impar, entonces S_n = (1 + a + ... + a^k) * (1 + a^(k+1))
# Implementar un algoritmo suma_potencias(a, n) que, por división y conquista,
# obtenga el valor de S_n en tiempo O(log n). Recomendamos hacer que la función
# recursiva devuelva tanto S_n como a^n. Justificar adecuadamente la complejidad
# de la función implementada.


def combinar_par(a, suma_k, pot_k):
    pot_k_mas_1 = pot_k * a
    suma_n = suma_k + pot_k_mas_1 * suma_k
    pot_n = pot_k * pot_k
    return suma_n, pot_n


def combinar_impar(a, suma_k, pot_k):
    pot_k_mas_1 = pot_k * a
    suma_n = suma_k * (1 + pot_k_mas_1)
    pot_n = pot_k * pot_k * a
    return suma_n, pot_n


def suma_y_potencia_rec(a, n):
    if n == 0:
        return 1, 1

    k = n // 2
    suma_k, pot_k = suma_y_potencia_rec(a, k)

    if n % 2 == 0:
        return combinar_par(a, suma_k, pot_k)
    
    return combinar_impar(a, suma_k, pot_k)


# ==============================================================================
# EJERCICIO 2 (Algoritmo Greedy)
# ==============================================================================
# Enunciado:
# Implementar un algoritmo greedy que, dado un número natural valor de n dígitos
# y otro natural k (menor a n), elimine exactamente k dígitos de valor, sin
# cambiar el orden relativo de los dígitos restantes, de manera que el número
# final obtenido sea lo más pequeño posible.
# Este problema puede resolverse de forma óptima, y se espera que así se
# resuelva. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar.
# Si no lo es, dar un contraejemplo. Justificar por qué es un algoritmo Greedy.
# Indicar y justificar la complejidad.


def _desapilar_mayores(pila: list[str], digito: str, k: int) -> int:
    while pila and k > 0 and pila[-1] > digito:
        pila.pop()
        k -= 1
    return k


def eliminar_k_digitos_greedy(valor: str, k: int) -> str:
    n = len(valor)
    
    if k <= 0:
        resultado = "".join(list(valor)).lstrip("0")
        return resultado if resultado else "0"
    if k >= n:
        return "0"

    pila: list[str] = []
    restantes = k

    for digito in valor:
        restantes = _desapilar_mayores(pila, digito, restantes)
        pila.append(digito)
        
    if k > 0:
        pila = pila[:-k]
    
    resultado = "".join(list(pila)).lstrip("0")
    return resultado if resultado else "0"


# ==============================================================================
# EJERCICIO 4 (Programación Dinámica)
# ==============================================================================
# Enunciado:
# Miguel es el hermano mayor de Juan (sí, el vago) pero, a diferencia de Juan,
# su ética laboral es intachable. Ni siquiera lo hace por el dinero. Lo hace por
# el prestigio. Su trabajo en la empresa es hacer presentaciones para clientes.
# Cada día trata con un cliente diferente. Sabe que trabajar con el cliente del
# día i le otorga p_i de "prestigio". Su objetivo es maximizar la suma de los
# prestigios obtenidos. A priori lo que haría sería simplemente trabajar de
# igual forma todos los días. Sin embargo, puede decidir hacer una "super
# presentación" para un cliente pero, como debe prepararla, los 2 días anteriores
# debe trabajar menos, lo cual hace que obtenga la mitad de prestigio de cada
# uno de esos días que si trabajara por completo. A cambio, el día que hace la
# "super presentación" obtiene el doble de prestigio. Puede hacer tantas "super
# presentaciones" como quiera, salvo los primeros dos días porque no tuvo tiempo
# de prepararla.
# Implementar un algoritmo que, utilizando programación dinámica, reciba un
# arreglo con los valores del prestigio ganado p_i y nos permita obtener el
# máximo de prestigio. Implementar también el algoritmo que permite reconstruir
# la solución. Indicar y justificar la complejidad de ambos algoritmos.


def _super_presentacion_valor(
    p: list[float],
    dp: list[float],
    i: int,
) -> float:
    prev_opt = dp[i - 3] if i >= 3 else 0.0
    return 2.0 * p[i] + 0.5 * p[i - 1] + 0.5 * p[i - 2] + prev_opt


def max_prestigio_dp(p: list[float]) -> tuple[float, list[float]]:
    n = len(p)
    if n == 0:
        return 0.0, []

    dp = [0.0] * n
    dp[0] = float(p[0])
    if n == 1:
        return dp[0], dp

    dp[1] = float(p[0]) + float(p[1])
    for i in range(2, n):
        normal = float(p[i]) + dp[i - 1]
        super_pres = _super_presentacion_valor(p, dp, i)
        dp[i] = max(normal, super_pres)

    return dp[n - 1], dp


def reconstruir_plan(p: list[float], dp: list[float]) -> list[str]:
    n = len(p)
    if n == 0:
        return []

    plan = [""] * n
    i = n - 1

    while i >= 2:
        normal = float(p[i]) + dp[i - 1]
        super_pres = _super_presentacion_valor(p, dp, i)

        if dp[i] == super_pres:
            plan[i] = "super"
            plan[i - 1] = "prep"
            plan[i - 2] = "prep"
            i -= 3
        else:
            plan[i] = "normal"
            i -= 1

    if i == 1:
        plan[1] = "normal"
        plan[0] = "normal"
    elif i == 0:
        plan[0] = "normal"

    return plan

