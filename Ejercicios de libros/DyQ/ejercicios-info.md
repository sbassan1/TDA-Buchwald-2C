# Análisis de Ejercicios de División y Conquista — Kleinberg & Tardos

Este documento presenta un compendio analítico y formal de todos los ejercicios (tanto los **Ejercicios Resueltos** como los **Ejercicios del Capítulo 5**) del libro de texto *Algorithm Design* de Jon Kleinberg y Éva Tardos. Se desglosa la formulación matemática, las relaciones de recurrencia, la demostración de complejidad asintótica y la arquitectura de diseño para la posterior resolución de cada problema en **Python 3**.

---

## 1. Fundamentos del Paradigma de División y Conquista

El paradigma de **División y Conquista** (*Divide and Conquer*) descompone un problema computacional de tamaño $n$ en tres fases estructuradas:

1. **Dividir**: Se fracciona la instancia del problema en $q$ subproblemas independientes de menor tamaño, típicamente de dimensión $n/2$ o $n/b$.
2. **Conquistar**: Se resuelven los subproblemas de forma recursiva. Cuando el subproblema alcanza un tamaño base $n \le c$, la solución se calcula de forma directa y elemental.
3. **Combinar**: Se construyen las soluciones parciales de los subproblemas para componer la solución global del problema original.

### Ecuación de Recurrencia y Teorema Maestro
La complejidad temporal $T(n)$ de estos algoritmos se modela mediante la relación de recurrencia:

$$T(n) \le q \cdot T\left(\frac{n}{2}\right) + O(n^d)$$

donde $q$ es el número de llamadas recursivas, $n/2$ es el tamaño del subproblema y $O(n^d)$ representa el trabajo computacional invertido en las fases de división y combinación.

De acuerdo con el Teorema Maestro:
- **Dominio de la raíz** ($q < 2^d$): El trabajo principal ocurre en el nivel superior $\implies T(n) = O(n^d)$.
- **Equilibrio de niveles** ($q = 2^d$): El trabajo es idéntico en cada nivel del árbol $\implies T(n) = O(n^d \log n)$.
- **Dominio de las hojas** ($q > 2^d$): El trabajo se concentra en los casos base $\implies T(n) = O(n^{\log_2 q})$.

---

## 2. Taxonomía y Cuadro Comparativo de Ejercicios

Para proporcionar un marco de referencia rápido antes de abordar el análisis individual, la siguiente tabla reúne la totalidad de los ejercicios de División y Conquista del Capítulo 5 de Kleinberg & Tardos, indicando su clasificación, tipo de entrada/salida, relación de recurrencia, complejidad temporal y la abstracción funcional para Python 3.

| # | Ejercicio | Clasificación | Ecuación de Recurrencia $T(n)$ | Complejidad Temporal | Complejidad Espacial | Estrategia Funcional en Python 3 |
|---|---|---|---|---|---|---|
| **ER1** | Arreglo Unimodal | Ejercicio Resuelto 1 | $T(n) \le T(n/2) + O(1)$ | $O(\log n)$ | $O(1)$ | Búsqueda binaria comparando vecinos `arr[mid-1]` y `arr[mid+1]`. |
| **ER2** | Compra/Venta de Acciones | Ejercicio Resuelto 2 | $T(n) \le 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(\log n)$ | Retorno de tupla `(min, max, profit, buy, sell)` entre mitades. |
| **E1** | Mediana de 2 BDs Ordenadas | Ejercicio 1 | $T(n) \le T(n/2) + O(1)$ | $O(\log n)$ | $O(1)$ | Comparación de medianas locales y descarte de mitades en log-step. |
| **E2** | Inversiones Significativas | Ejercicio 2 | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(n)$ | Modificación de MergeSort con técnica de dos punteros previa a fusión. |
| **E3** | Tarjetas Equivalentes (Mayoría) | Ejercicio 3 | $T(n) \le 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(\log n)$ | Candidatos mayoritarios por mitades y validación global con probador. |
| **E4** | Fuerzas de Coulomb (FFT) | Ejercicio 4 | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(n)$ | Convolución de cargas y distancias mediante `numpy.fft` o FFT propia. |
| **E5** | Visibilidad de Líneas 2D | Ejercicio 5 | $T(n) = 2T(n/2) + O(n)$ | $O(n \log n)$ | $O(n)$ | Ordenamiento por pendiente e intersección de envolventes superiores. |
| **E6** | Mínimo Local en Árbol Binario | Ejercicio 6 | $T(n) \le T(n/2) + O(1)$ | $O(\log n)$ | $O(\log n)$ | Descenso codicioso (*greedy descent*) hacia el hijo de menor valor. |
| **E7** | Mínimo Local en Rejilla $n \times n$ | Ejercicio 7 | $T(n) \le T(n/2) + O(n)$ | $O(n)$ | $O(\log n)$ | Cruz central ("+") y marco exterior, descendiendo al cuadrante menor. |

---

## 3. Análisis Detallado de Ejercicios Resueltos

### Ejercicio Resuelto 1: Búsqueda de Elemento Pico en Arreglo Unimodal
*Sección 5.6 / Solved Exercise 1 del texto base.*

#### Descripción y Contexto
Se proporciona un arreglo $A[1 \dots n]$ de elementos reales distintos con la propiedad de ser **unimodal**: existe un índice desconocido $p \in \{1, \dots, n\}$ tal que los elementos incrementan estrictamente hasta $A[p]$ y luego decrementan estrictamente hasta $A[n]$. El objetivo es determinar el índice del pico $p$ realizando a lo sumo $O(\log n)$ lecturas de elementos de $A$.

#### Algoritmo de División y Conquista
1. Se evalúa el punto medio $m = \lfloor (low + high) / 2 \rfloor$.
2. Se consultan las entradas $A[m-1]$, $A[m]$ y $A[m+1]$.
3. **Análisis de pendientes**:
   - **Pendiente Ascendente** ($A[m-1] < A[m] < A[m+1]$): El valor sigue creciendo hacia la derecha. El pico debe encontrarse en la mitad superior $m+1 \dots high$.
   - **Pendiente Descendente** ($A[m-1] > A[m] > A[m+1]$): El valor viene decreciendo desde la izquierda. El pico debe encontrarse en la mitad inferior $low \dots m-1$.
   - **Pico Encontrado** ($A[m] > A[m-1]$ y $A[m] > A[m+1]$): El punto $m$ satisface la condición de máximo local y global, por lo que $p = m$.

#### Análisis de Complejidad y Recurrencia
Cada paso realiza $O(1)$ comparaciones y descarta el $50\%$ de los elementos restantes.

$$T(n) \le T\left(\frac{n}{2}\right) + O(1) \implies T(n) = O(\log n)$$

#### Estrategia de Implementación en Python 3
Se implementa una función de búsqueda binaria que acepta el arreglo y los límites `low` y `high`:

```python
def find_unimodal_peak(arr: list[float], low: int, high: int) -> int:
    if low == high:
        return low
    if high == low + 1:
        return low if arr[low] > arr[high] else high
    
    mid = (low + high) // 2
    if arr[mid] > arr[mid - 1] and arr[mid] > arr[mid + 1]:
        return mid
    elif arr[mid - 1] < arr[mid] < arr[mid + 1]:
        return find_unimodal_peak(arr, mid + 1, high)
    else:
        return find_unimodal_peak(arr, low, mid - 1)
```

---


### Ejercicio Resuelto 2: Maximización de Ganancia en Compra y Venta de Acciones
*Sección 5.6 / Solved Exercise 2 del texto base.*


#### Descripción y Contexto
Se disponen de los precios de una acción $p(1), p(2), \dots, p(n)$ a lo largo de $n$ días consecutivos. Se busca hallar el día de compra $i$ y el día de venta $j$ ($i < j$) que maximicen el beneficio neto $p(j) - p(i)$ en tiempo $O(n \log n)$.

#### Algoritmo de División y Conquista
1. Se dividen los días en dos subconjuntos equitativos: $S = \{1, \dots, n/2\}$ y $S' = \{n/2+1, \dots, n\}$.
2. Se resuelve recursivamente la mejor transacción interna en $S$ y la mejor transacción interna en $S'$.
3. Se analiza el caso cruzado (comprar en $S$ y vender en $S'$):
   - La ganancia máxima cruzada se obtiene comprando el día de precio mínimo en $S$ ($\min_{i \in S} p(i)$) y vendiendo el día de precio máximo en $S'$ ($\max_{j \in S'} p(j)$).
4. La solución óptima es el máximo de las tres alternativas.

#### Análisis de Complejidad y Recurrencia
Se resuelven dos subproblemas de tamaño $n/2$ y se encuentran el mínimo y máximo linealmente en $O(n)$:

$$T(n) \le 2T\left(\frac{n}{2}\right) + O(n) \implies T(n) = O(n \log n)$$

#### Estrategia de Implementación en Python 3
La función recursiva devuelve una tupla `(min_price, max_price, max_profit, buy_day, sell_day)`:

```python
def max_stock_profit_dc(prices: list[float], low: int, high: int) -> tuple[float, float, float, int, int]:
    if low == high:
        return (prices[low], prices[low], 0.0, low, low)
    
    mid = (low + high) // 2
    min_l, max_l, profit_l, buy_l, sell_l = max_stock_profit_dc(prices, low, mid)
    min_r, max_r, profit_r, buy_r, sell_r = max_stock_profit_dc(prices, mid + 1, high)
    
    cross_profit = max_r - min_l
    
    if profit_l >= profit_r and profit_l >= cross_profit:
        best_profit, buy_d, sell_d = profit_l, buy_l, sell_l
    elif profit_r >= profit_l and profit_r >= cross_profit:
        best_profit, buy_d, sell_d = profit_r, buy_r, sell_r
    else:
        best_profit, buy_d, sell_d = cross_profit, prices.index(min_l, low, mid + 1), prices.index(max_r, mid + 1, high + 1)
        
    return (min(min_l, min_r), max(max_l, max_r), best_profit, buy_d, sell_d)
```

---

## 4. Análisis Detallado de los Ejercicios Propuestos

### Ejercicio 1: Mediana de Dos Bases de Datos Ordenadas
*Capítulo 5, Ejercicio 1.*

#### Enunciado del Problema
Se tienen dos bases de datos que contienen cada una $n$ valores numéricos distintos y ordenados. Se desea calcular la mediana global de los $2n$ elementos (definida como el $n$-ésimo elemento más pequeño) realizando como máximo $O(\log n)$ consultas a las bases de datos.

#### Algoritmo de División y Conquista
1. Consultar la mediana de la base de datos $A$, $m_A = A[\lfloor n/2 \rfloor]$, y la de $B$, $m_B = B[\lfloor n/2 \rfloor]$.
2. Si $m_A == m_B$, entonces $m_A$ es la mediana global del conjunto combinado.
3. Si $m_A < m_B$:
   - La mediana global no puede residir en la primera mitad de $A$ (elementos en $A[1 \dots \lfloor n/2 \rfloor]$ son menores que al menos $n$ elementos) ni en la segunda mitad de $B$ (elementos en $B[\lfloor n/2 \rfloor \dots n]$ son mayores que al menos $n$ elementos).
   - Se descarta el $50\%$ de $A$ por la izquierda y el $50\%$ de $B$ por la derecha, reduciendo el problema a buscar la mediana de los segmentos restantes de longitud $n/2$.
4. Si $m_A > m_B$, se descarta la mitad derecha de $A$ y la mitad izquierda de $B$.

#### Demostración de Complejidad
En cada paso se realiza $O(1)$ operaciones y se reduce el problema a la mitad de elementos de cada base de datos:

$$T(n) \le T\left(\frac{n}{2}\right) + O(1) \implies O(\log n) \text{ consultas}$$

#### Esquema en Python 3
```python
def find_median_two_databases(db_a: list[int], db_b: list[int], 
                              low_a: int, high_a: int, 
                              low_b: int, high_b: int) -> int:
    n = high_a - low_a + 1
    if n == 1:
        return min(db_a[low_a], db_b[low_b])
    if n == 2:
        return max(db_a[low_a], db_b[low_b]) # Para n=2, el n-ésimo es max de los dos menores o min de los mayores
        
    mid_a = (low_a + high_a) // 2
    mid_b = (low_b + high_b) // 2
    
    if db_a[mid_a] == db_b[mid_b]:
        return db_a[mid_a]
    elif db_a[mid_a] < db_b[mid_b]:
        return find_median_two_databases(db_a, db_b, mid_a, high_a, low_b, mid_b)
    else:
        return find_median_two_databases(db_a, db_b, low_a, mid_a, mid_b, high_b)
```

---

### Ejercicio 2: Conteo de Inversiones Significativas
*Capítulo 5, Ejercicio 2.*

#### Enunciado del Problema
Dada una secuencia de números distintos $a_1, a_2, \dots, a_n$, una *inversión significativa* es un par de índices $i < j$ tal que $a_i > 2 a_j$. Diseñar un algoritmo $O(n \log n)$ para contar la cantidad total de inversiones significativas.

#### Algoritmo de División y Conquista
1. Dividir el arreglo en dos mitades $L$ y $R$.
2. Recursivamente ordenar y contar las inversiones significativas en $L$ y en $R$.
3. **Conteo Cruzado ($O(n)$)**: Con $L$ y $R$ ordenadas, se recorre cada elemento $a_j \in R$. Se mantiene un puntero $i$ en $L$ que avanza mientras $a_i \le 2 a_j$. Cuando $a_i > 2 a_j$, debido al ordenamiento, todos los elementos desde $i$ hasta el final de $L$ cumplen $a_k > 2 a_j$. Se suma $|L| - i$ al contador de inversiones.
4. **Fusión ($O(n)$)**: Se realiza la ordenación tradicional por mezcla (*merge*) de $L$ y $R$.

#### Demostración de Complejidad
$$T(n) = 2T\left(\frac{n}{2}\right) + O(n) \implies T(n) = O(n \log n)$$

#### Esquema en Python 3
```python
def count_significant_inversions(arr: list[int]) -> tuple[int, list[int]]:
    if len(arr) <= 1:
        return 0, arr
    
    mid = len(arr) // 2
    count_l, left = count_significant_inversions(arr[:mid])
    count_r, right = count_significant_inversions(arr[mid:])
    
    # Conteo cruzado de inversiones significativas
    cross_count = 0
    i = 0
    for j in range(len(right)):
        while i < len(left) and left[i] <= 2 * right[j]:
            i += 1
        cross_count += len(left) - i
        
    # Mezcla tradicional (Merge)
    merged = []
    p1, p2 = 0, 0
    while p1 < len(left) and p2 < len(right):
        if left[p1] <= right[p2]:
            merged.append(left[p1])
            p1 += 1
        else:
            merged.append(right[p2])
            p2 += 1
    merged.extend(left[p1:])
    merged.extend(right[p2:])
    
    return count_l + count_r + cross_count, merged
```

---

### Ejercicio 3: Detección de Tarjetas Equivalentes (Mayoría Absoluta)
*Capítulo 5, Ejercicio 3.*

#### Enunciado del Problema
Se dispone de un conjunto de $n$ tarjetas bancarias y de un dispositivo probador (*equivalence tester*) que indica si dos tarjetas corresponden a la misma cuenta. Determinar si existe un grupo de más de $n/2$ tarjetas equivalentes entre sí mediante a lo sumo $O(n \log n)$ llamadas al probador.

#### Algoritmo de División y Conquista
1. Dividir las $n$ tarjetas en dos subconjuntos $L$ y $R$ de tamaño $n/2$.
2. Hallar de forma recursiva el elemento mayoritario candidato de $L$ ($c_L$) y de $R$ ($c_R$).
3. **Fase de Verificación Global**:
   - Un elemento solo puede ser el mayoritario del conjunto completo de $n$ tarjetas si es el mayoritario de al menos una de sus mitades ($L$ o $R$).
   - Si $c_L$ existe, se cuenta su frecuencia exacta en todo el arreglo realizando $n$ pruebas de equivalencia.
   - Si $c_R$ existe (y es distinto de $c_L$), se cuenta su frecuencia en todo el arreglo.
4. Si la frecuencia de $c_L$ o de $c_R$ supera $n/2$, se retorna dicho candidato; de lo contrario, no existe mayoría.

#### Demostración de Complejidad
$$T(n) \le 2T\left(\frac{n}{2}\right) + O(n) \implies T(n) = O(n \log n)$$

#### Esquema en Python 3
```python
def find_majority_card(cards: list[any], tester: Callable[[any, any], bool]) -> Optional[any]:
    def helper(low: int, high: int) -> Optional[any]:
        if low == high:
            return cards[low]
        
        mid = (low + high) // 2
        cand_l = helper(low, mid)
        cand_r = helper(mid + 1, high)
        
        if cand_l is not None and cand_r is not None and tester(cand_l, cand_r):
            return cand_l
        
        # Validar candidatos contra el rango completo actual [low, high]
        for cand in (cand_l, cand_r):
            if cand is not None:
                count = sum(1 for i in range(low, high + 1) if tester(cards[i], cand))
                if count > (high - low + 1) // 2:
                    return cand
        return None

    return helper(0, len(cards) - 1)
```

---

### Ejercicio 4: Cálculo Eficiente de Fuerzas de Coulomb (FFT / Convolución)
*Capítulo 5, Ejercicio 4.*

#### Enunciado del Problema
Dadas $n$ partículas en una dimensión en las posiciones $1 \dots n$ con cargas $q_1, \dots, q_n$, la fuerza neta $F_j$ ejercida sobre la partícula $j$ viene dada por la Ley de Coulomb:

$$F_j = \sum_{i < j} \frac{C q_i q_j}{(j-i)^2} - \sum_{i > j} \frac{C q_i q_j}{(j-i)^2}$$

Diseñar un algoritmo $O(n \log n)$ para calcular la fuerza neta $F_j$ sobre todas las partículas $j \in \{1, \dots, n\}$.

#### Algoritmo de División y Conquista (Convolución Discreta)
1. Aislar el término de cargas $q_j$: $F_j^{(1)} = q_j \sum_{i=1}^{j-1} q_i \frac{C}{(j-i)^2}$.
2. Definir dos vectores de longitud $n$:
   - Vector de Cargas: $A = [q_1, q_2, \dots, q_n]$.
   - Vector de Inverso de Distancias al Cuadrado: $B = [0, C/1^2, C/2^2, \dots, C/(n-1)^2]$.
3. Notar que la sumatoria $\sum_{i=1}^{j-1} A_i B_{j-i}$ corresponde exactamente al componente $j$-ésimo de la **convolución de vectores** $A * B$.
4. Mediante la Transformada Rápida de Fourier (FFT), la convolución se calcula transformando los vectores al dominio complejo de raíces de la unidad, multiplicándolos punto a punto en $O(n)$ y aplicando la FFT inversa, todo en $O(n \log n)$.
5. Aplicar la misma técnica para el segundo término de la fuerza invirtiendo los arreglos.

#### Demostración de Complejidad
$$T(n) = 2T\left(\frac{n}{2}\right) + O(n) \implies O(n \log n)$$

#### Esquema en Python 3
```python
import numpy as np

def compute_coulomb_forces(q: list[float], C: float = 1.0) -> list[float]:
    n = len(q)
    A = np.array(q, dtype=complex)
    
    B = np.zeros(n, dtype=complex)
    for k in range(1, n):
        B[k] = C / (k ** 2)
        
    # Tamaño padding a potencia de 2 para FFT rápida
    fft_len = 2 ** int(np.ceil(np.log2(2 * n)))
    
    fft_A = np.fft.fft(A, fft_len)
    fft_B = np.fft.fft(B, fft_len)
    
    conv_1 = np.fft.ifft(fft_A * fft_B).real
    
    # Fuerzas resultantes término 1
    forces_left = [q[j] * conv_1[j] for j in range(n)]
    
    # Proceso simétrico para el término derecho invirtiendo cargas
    A_rev = np.array(q[::-1], dtype=complex)
    fft_A_rev = np.fft.fft(A_rev, fft_len)
    conv_2 = np.fft.ifft(fft_A_rev * fft_B).real
    forces_right = [q[j] * conv_2[n - 1 - j] for j in range(n)]
    
    return [forces_left[j] - forces_right[j] for j in range(n)]
```

---

### Ejercicio 5: Eliminación de Superficies Ocultas (Visibilidad de Líneas en 2D)
*Capítulo 5, Ejercicio 5.*

#### Enunciado del Problema
Dadas $n$ líneas no verticales en el plano $2D$, expresadas como $y = m_i x + b_i$, determinar cuáles líneas son visibles desde $y = +\infty$ (es decir, cuáles forman la envolvente superior) en tiempo $O(n \log n)$.

#### Algoritmo de División y Conquista
1. **Ordenamiento Previo**: Ordenar las líneas por pendiente $m_i$ de menor a mayor en $O(n \log n)$.
2. **Dividir**: Partir el conjunto ordenado en dos mitades $L$ y $R$.
3. **Conquistar**: Calcular recursivamente la envolvente superior de $L$ y la de $R$. Cada envolvente se almacena como una secuencia ordenada de segmentos de línea visibles.
4. **Combinar ($O(n)$)**:
   - Como las líneas de $L$ tienen pendiente estrictamente menor que las líneas de $R$, las dos envolventes superiores se intersectan en un único punto $x^*$.
   - A la izquierda de $x^*$ domina la envolvente de $L$; a la derecha domina la envolvente de $R$.
   - Se localiza dicho punto de intersección $x^*$ escaneando linealmente los segmentos de las dos envolventes y fusionando ambas listas.

#### Demostración de Complejidad
$$T(n) = 2T\left(\frac{n}{2}\right) + O(n) \implies T(n) = O(n \log n)$$

#### Esquema en Python 3
```python
def line_intersection(l1: tuple[float, float], l2: tuple[float, float]) -> float:
    m1, b1 = l1
    m2, b2 = l2
    return (b2 - b1) / (m1 - m2)

def upper_envelope(lines: list[tuple[float, float]]) -> list[tuple[float, float]]:
    # Ordenar por pendiente m de menor a mayor
    sorted_lines = sorted(lines, key=lambda x: (x[0], x[1]))
    
    # Algoritmo de envolvente superior mediante pila (Stack/Graham-like)
    stack = []
    for line in sorted_lines:
        while len(stack) >= 2:
            x_prev = line_intersection(stack[-2], stack[-1])
            x_curr = line_intersection(stack[-1], line)
            if x_curr <= x_prev:
                stack.pop()
            else:
                break
        stack.append(line)
    return stack
```

---

### Ejercicio 6: Mínimo Local en un Árbol Binario Completo
*Capítulo 5, Ejercicio 6.*

#### Enunciado del Problema
Dado un árbol binario completo $T$ de $n = 2^d - 1$ nodos con etiquetas reales distintas $x_v$, encontrar un *mínimo local* (un nodo cuyo valor sea estrictamente menor que el de todos sus vecinos adyacentes en el árbol) realizando a lo sumo $O(\log n)$ consultas.

#### Algoritmo de División y Conquista (Descenso Codicioso)
1. Consultar la etiqueta del nodo raíz $r$ y de sus dos hijos $v_L$ y $v_R$.
2. **Condición de Parada**: Si $x_r < x_{v_L}$ y $x_r < x_{v_R}$, el nodo $r$ es un mínimo local.
3. **Descenso Recursivo**: Si $x_r$ no es mínimo local, seleccionar el hijo con la menor etiqueta entre $v_L$ y $v_R$. Supóngase $x_{v_L} < x_r$.
4. Descender recursivamente únicamente hacia el subárbol izquierdo $T_L$.
5. **Invariante de Correctitud**: Al descender hacia el vecino menor, la raíz de $T_L$ ($v_L$) tiene una etiqueta menor que su nodo padre exterior ($r$). Por inducción, debe existir al menos un mínimo local contenido dentro del subárbol $T_L$.

#### Demostración de Complejidad
En cada nivel del árbol se realizan $O(1)$ consultas y la altura del árbol binario completo es $d = \log_2(n+1)$:

$$T(n) \le T\left(\frac{n}{2}\right) + O(1) \implies T(n) = O(\log n)$$

#### Esquema en Python 3
```python
def find_local_min_binary_tree(tree_nodes: list[float], node_idx: int) -> int:
    n = len(tree_nodes)
    left_child = 2 * node_idx + 1
    right_child = 2 * node_idx + 2
    
    val_curr = tree_nodes[node_idx]
    val_left = tree_nodes[left_child] if left_child < n else float('inf')
    val_right = tree_nodes[right_child] if right_child < n else float('inf')
    
    if val_curr < val_left and val_curr < val_right:
        return node_idx
    elif val_left < val_right:
        return find_local_min_binary_tree(tree_nodes, left_child)
    else:
        return find_local_min_binary_tree(tree_nodes, right_child)
```

---

### Ejercicio 7: Mínimo Local en una Rejilla $n \times n$ (Grid Graph)
*Capítulo 5, Ejercicio 7.*

#### Enunciado del Problema
Dada una rejilla bidimensional (grid) de $n \times n$ nodos (total $n^2$ nodos) con etiquetas reales distintas, diseñar un algoritmo que encuentre un mínimo local realizando como máximo $O(n)$ consultas a los nodos.

#### Algoritmo de División y Conquista
1. Trazar la fila central $\lfloor n/2 \rfloor$ y la columna central $\lfloor n/2 \rfloor$ de la rejilla (formando una cruz en "+") junto con los bordes del marco actual.
2. Encontrar el nodo $v_{min}$ que contenga el valor mínimo absoluto entre todos los nodos que conforman dicha cruz y marco. Esto toma $O(n)$ consultas.
3. Consultar las etiquetas de los 4 vecinos adyacentes de $v_{min}$ (arriba, abajo, izquierda, derecha).
4. **Condición de Éxito**: Si $v_{min}$ es menor que todos sus vecinos, entonces $v_{min}$ es un mínimo local global y el algoritmo termina.
5. **Paso Recursivo**: Si existe un vecino $u$ con etiqueta menor que $v_{min}$, este vecino $u$ residirá en uno de los 4 subcuadrantes de la rejilla de tamaño $(n/2) \times (n/2)$.
6. Recurrir únicamente dentro del subcuadrante de tamaño $(n/2) \times (n/2)$ que contiene a $u$.

#### Demostración de Complejidad
En una rejilla de tamaño $k \times k$, la búsqueda del mínimo en la cruz toma $O(k)$ consultas. La relación de recurrencia es:

$$T(k) = T\left(\frac{k}{2}\right) + O(k)$$

Al desplegar la suma geométrica decreciente:

$$T(n) = O(n) + O\left(\frac{n}{2}\right) + O\left(\frac{n}{4}\right) + \dots = O(n) \text{ consultas}$$

#### Esquema en Python 3
```python
def find_local_min_grid(grid: list[list[float]], r1: int, r2: int, c1: int, c2: int) -> tuple[int, int]:
    if r1 == r2 and c1 == c2:
        return (r1, c1)
    
    mid_r = (r1 + r2) // 2
    mid_c = (c1 + c2) // 2
    
    min_val = float('inf')
    min_pos = (-1, -1)
    
    # Escanear fila central y columna central
    for c in range(c1, c2 + 1):
        if grid[mid_r][c] < min_val:
            min_val = grid[mid_r][c]
            min_pos = (mid_r, c)
            
    for r in range(r1, r2 + 1):
        if grid[r][mid_c] < min_val:
            min_val = grid[r][mid_c]
            min_pos = (r, mid_c)
            
    # Verificar vecinos del mínimo hallado en la cruz
    curr_r, curr_c = min_pos
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = curr_r + dr, curr_c + dc
        if r1 <= nr <= r2 and c1 <= nc <= c2:
            neighbors.append((grid[nr][nc], nr, nc))
            
    min_neighbor = min(neighbors, key=lambda x: x[0]) if neighbors else (float('inf'), -1, -1)
    
    if min_val < min_neighbor[0]:
        return min_pos
    else:
        # Descender al cuadrante donde reside el vecino menor
        _, nr, nc = min_neighbor
        sub_r1 = r1 if nr < mid_r else (mid_r + 1 if nr > mid_r else mid_r)
        sub_r2 = mid_r - 1 if nr < mid_r else (r2 if nr > mid_r else mid_r)
        sub_c1 = c1 if nc < mid_c else (mid_c + 1 if nc > mid_c else mid_c)
        sub_c2 = mid_c - 1 if nc < mid_c else (c2 if nc > mid_c else mid_c)
        
        return find_local_min_grid(grid, max(r1, sub_r1), min(r2, sub_r2), max(c1, sub_c1), min(c2, sub_c2))
```

---

## 5. Guía de Arquitectura e Implementación Completa en Python 3

Para compilar y ejecutar las soluciones de estos 9 ejercicios de División y Conquista en Python 3, se proporciona la siguiente plantilla orientada a objetos y con tipado estático (`typing`).

```python
"""
Módulo de Soluciones: Ejercicios de División y Conquista (Kleinberg & Tardos)
"""

import sys
import numpy as np
from typing import List, Tuple, Optional, Callable

sys.setrecursionlimit(200000)

class DivideAndConquer:
    @staticmethod
    def unimodal_peak(arr: List[float]) -> int:
        def search(low: int, high: int) -> int:
            if low == high:
                return low
            mid = (low + high) // 2
            if arr[mid] > arr[mid - 1] and arr[mid] > arr[mid + 1]:
                return mid
            elif arr[mid - 1] < arr[mid] < arr[mid + 1]:
                return search(mid + 1, high)
            else:
                return search(low, mid - 1)
        return search(0, len(arr) - 1)

    @staticmethod
    def max_stock_profit(prices: List[float]) -> Tuple[float, int, int]:
        def solve(low: int, high: int) -> Tuple[float, float, float, int, int]:
            if low == high:
                return (prices[low], prices[low], 0.0, low, low)
            mid = (low + high) // 2
            min_l, max_l, prof_l, b_l, s_l = solve(low, mid)
            min_r, max_r, prof_r, b_r, s_r = solve(mid + 1, high)
            cross_prof = max_r - min_l
            
            if prof_l >= prof_r and prof_l >= cross_prof:
                return (min(min_l, min_r), max(max_l, max_r), prof_l, b_l, s_l)
            elif prof_r >= prof_l and prof_r >= cross_prof:
                return (min(min_l, min_r), max(max_l, max_r), prof_r, b_r, s_r)
            else:
                b_idx = prices.index(min_l, low, mid + 1)
                s_idx = prices.index(max_r, mid + 1, high + 1)
                return (min(min_l, min_r), max(max_l, max_r), cross_prof, b_idx, s_idx)
                
        _, _, profit, buy, sell = solve(0, len(prices) - 1)
        return profit, buy, sell

    @staticmethod
    def two_db_median(db_a: List[int], db_b: List[int]) -> int:
        def solve(la: int, ha: int, lb: int, hb: int) -> int:
            n = ha - la + 1
            if n == 1:
                return min(db_a[la], db_b[lb])
            if n == 2:
                return max(db_a[la], db_b[lb])
            ma = (la + ha) // 2
            mb = (lb + hb) // 2
            if db_a[ma] == db_b[mb]:
                return db_a[ma]
            elif db_a[ma] < db_b[mb]:
                return solve(ma, ha, lb, mb)
            else:
                return solve(la, ma, mb, hb)
        return solve(0, len(db_a) - 1, 0, len(db_b) - 1)

    @staticmethod
    def significant_inversions(arr: List[int]) -> Tuple[int, List[int]]:
        if len(arr) <= 1:
            return 0, arr
        mid = len(arr) // 2
        cl, left = DivideAndConquer.significant_inversions(arr[:mid])
        cr, right = DivideAndConquer.significant_inversions(arr[mid:])
        
        cross = 0
        i = 0
        for j in range(len(right)):
            while i < len(left) and left[i] <= 2 * right[j]:
                i += 1
            cross += len(left) - i
            
        merged = []
        p1, p2 = 0, 0
        while p1 < len(left) and p2 < len(right):
            if left[p1] <= right[p2]:
                merged.append(left[p1])
                p1 += 1
            else:
                merged.append(right[p2])
                p2 += 1
        merged.extend(left[p1:])
        merged.extend(right[p2:])
        return cl + cr + cross, merged

    @staticmethod
    def majority_card(cards: List[any], tester: Callable[[any, any], bool]) -> Optional[any]:
        def solve(low: int, high: int) -> Optional[any]:
            if low == high:
                return cards[low]
            mid = (low + high) // 2
            cl = solve(low, mid)
            cr = solve(mid + 1, high)
            if cl is not None and cr is not None and tester(cl, cr):
                return cl
            for c in (cl, cr):
                if c is not None:
                    cnt = sum(1 for i in range(low, high + 1) if tester(cards[i], c))
                    if cnt > (high - low + 1) // 2:
                        return c
            return None
        return solve(0, len(cards) - 1)

    @staticmethod
    def coulomb_forces(q: List[float], C: float = 1.0) -> List[float]:
        n = len(q)
        A = np.array(q, dtype=complex)
        B = np.array([0.0] + [C / (k ** 2) for k in range(1, n)], dtype=complex)
        size = 2 ** int(np.ceil(np.log2(2 * n)))
        
        fA = np.fft.fft(A, size)
        fB = np.fft.fft(B, size)
        c1 = np.fft.ifft(fA * fB).real
        
        fA_rev = np.fft.fft(A[::-1], size)
        c2 = np.fft.ifft(fA_rev * fB).real
        
        return [q[j] * c1[j] - q[j] * c2[n - 1 - j] for j in range(n)]

    @staticmethod
    def line_visibility(lines: List[Tuple[float, float]]) -> List[Tuple[float, float]]:
        sorted_lines = sorted(lines, key=lambda x: (x[0], x[1]))
        stack = []
        for line in sorted_lines:
            while len(stack) >= 2:
                x1 = (stack[-1][1] - stack[-2][1]) / (stack[-2][0] - stack[-1][0])
                x2 = (line[1] - stack[-1][1]) / (stack[-1][0] - line[0])
                if x2 <= x1:
                    stack.pop()
                else:
                    break
            stack.append(line)
        return stack

    @staticmethod
    def tree_local_min(tree: List[float]) -> int:
        n = len(tree)
        def search(idx: int) -> int:
            left, right = 2 * idx + 1, 2 * idx + 2
            vl = tree[left] if left < n else float('inf')
            vr = tree[right] if right < n else float('inf')
            if tree[idx] < vl and tree[idx] < vr:
                return idx
            return search(left) if vl < vr else search(right)
        return search(0)

    @staticmethod
    def grid_local_min(grid: List[List[float]]) -> Tuple[int, int]:
        def search(r1: int, r2: int, c1: int, c2: int) -> Tuple[int, int]:
            if r1 == r2 and c1 == c2:
                return (r1, c1)
            mr, mc = (r1 + r2) // 2, (c1 + c2) // 2
            min_val, min_pos = float('inf'), (-1, -1)
            for c in range(c1, c2 + 1):
                if grid[mr][c] < min_val:
                    min_val, min_pos = grid[mr][c], (mr, c)
            for r in range(r1, r2 + 1):
                if grid[r][mc] < min_val:
                    min_val, min_pos = grid[r][mc], (r, mc)
            cr, cc = min_pos
            neighbors = []
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = cr + dr, cc + dc
                if r1 <= nr <= r2 and c1 <= nc <= c2:
                    neighbors.append((grid[nr][nc], nr, nc))
            min_nbr = min(neighbors, key=lambda x: x[0]) if neighbors else (float('inf'), -1, -1)
            if min_val < min_nbr[0]:
                return min_pos
            else:
                _, nr, nc = min_nbr
                sub_r1 = r1 if nr < mr else (mr + 1 if nr > mr else mr)
                sub_r2 = mr - 1 if nr < mr else (r2 if nr > mr else mr)
                sub_c1 = c1 if nc < mc else (mc + 1 if nc > mc else mc)
                sub_c2 = mc - 1 if nc < mc else (c2 if nc > mc else mc)
                return search(max(r1, sub_r1), min(r2, sub_r2), max(c1, sub_c1), min(c2, sub_c2))
        return search(0, len(grid) - 1, 0, len(grid[0]) - 1)
```
