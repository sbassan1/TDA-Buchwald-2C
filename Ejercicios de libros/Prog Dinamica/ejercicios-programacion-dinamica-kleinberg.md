# Ej N°1: Colocación de Carteles Publicitarios (Billboard Placement)
## Consigna
> Se administra la colocación de carteles publicitarios a lo largo de una autopista de $M$ millas. Las posibles ubicaciones para los carteles están dadas por puntos $x_1, x_2, \dots, x_n \in [0, M]$ (expresados en millas desde el inicio de la autopista). Si se coloca un cartel en la ubicación $x_i$, se obtiene un ingreso de $r_i > 0$. Las regulaciones del departamento de transporte exigen que no se coloquen dos carteles a una distancia menor o igual a 5 millas entre sí. Diseñar un algoritmo dinámico que determine el ingreso total máximo que se puede obtener respetando la restricción de distancia.

* **Tip (Enfoque Bottom-Up):** Ordena los sitios por posición $x_i$. Construye un arreglo DP unidimensional `dp` de tamaño $n+1$ donde `dp[j]` representa el ingreso máximo considerando únicamente los primeros $j$ sitios. Para el sitio $j$, precalcula $e(j)$ como el índice del último sitio con $x_j - x_{e(j)} > 5$. En cada paso $j$, evalúa si colocar el cartel en $x_j$ o no: `dp[j] = max(dp[j-1], r[j-1] + dp[e(j)])`.
* **Parámetros:**
  - `M` (`float`): Longitud total de la autopista en millas.
  - `x` (`list[float]`): Posiciones de los $n$ sitios posibles para los carteles.
  - `r` (`list[float]`): Ingresos generados por colocar un cartel en cada sitio respectivo.
* **Esqueleto de función:**
```python
def max_billboard_revenue(M: float, x: list[float], r: list[float]) -> float:
    pass
```

---

# Ej N°2: Alineamiento de Secuencias con Librería (Genetic Sequence Alignment)
## Consigna
> Dada una secuencia genética objetivo $A$ de longitud $m$ y una librería $L = \{B_1, B_2, \dots, B_k\}$ de secuencias cortas (cada una de longitud a lo sumo $n$), se desea encontrar una secuencia formada por la concatenación de cadenas pertenientes a $L$ (permitiendo repeticiones) cuyo costo de alineamiento con respecto a $A$ sea mínimo. Se asume dada una función $c(t, j)$ que devuelve el costo del mejor alineamiento entre la subcadena $A[t..j]$ y cualquier cadena individual de la librería $L$.

* **Tip (Enfoque Bottom-Up):** Define una tabla `dp` de tamaño $m+1$ donde `dp[j]` almacena el costo mínimo de alinear el prefijo $A[:j]$ con una concatenación válida de $L$. Caso base: `dp[0] = 0`. Para cada posición $j$ de $1$ a $m$, busca la posición de corte óptima $t < j$ correspondiente a la última cadena concatenada: `dp[j] = min_{0 <= t < j} (c(t+1, j) + dp[t])`.
* **Parámetros:**
  - `A` (`str`): Cadena objetivo de ADN de longitud $m$.
  - `L` (`list[str]`): Librería de $k$ cadenas disponibles para concatenación.
  - `gap_cost` (`float`): Costo de penalización por hueco (gap).
  - `mismatch_cost` (`dict`): Matriz o diccionario con las penalizaciones por desalineación entre pares de caracteres.
* **Esqueleto de función:**
```python
def min_concatenation_alignment(A: str, L: list[str], gap_cost: float, mismatch_cost: dict) -> float:
    pass
```

---

# Ej N°3: Conjunto Independiente de Peso Máximo en un Camino (Weighted Independent Set on a Path)
## Consigna
> Dado un grafo camino $G = (V, E)$ compuesto por $n$ vértices indexados secuencialmente de $1$ a $n$, donde cada vértice $v_i$ tiene asociado un peso positivo $w_i > 0$, encontrar un conjunto independiente de vértices (un subconjunto de vértices tal que ningún par de ellos sea adyacente en el camino) cuya suma total de pesos sea la máxima posible.

* **Tip (Enfoque Bottom-Up):** Crea un arreglo `dp` de tamaño $n+1$ donde `dp[i]` contiene el peso máximo obtenido considerando los primeros $i$ vértices. Casos base: `dp[0] = 0`, `dp[1] = w[0]`. Para $i$ desde $2$ hasta $n$, la alternativa en el vértice $i$ es no incluirlo (`dp[i-1]`) o incluirlo excluyendo su vecino anterior (`w[i-1] + dp[i-2]`), resultando en: `dp[i] = max(dp[i-1], w[i-1] + dp[i-2])`.
* **Parámetros:**
  - `w` (`list[float]`): Lista de pesos positivos asociados a los $n$ vértices del camino.
* **Esqueleto de función:**
```python
def max_weight_independent_set_path(w: list[float]) -> float:
    pass
```

---

# Ej N°4: Planificación de Trabajos de Alto y Bajo Estrés (Weekly Stress Job Scheduling)
## Consigna
> Durante un periodo de $n$ semanas se debe seleccionar el tipo de trabajo a realizar cada semana. Para la semana $i$, se dispone de un trabajo de bajo estrés con ganancia $e_i \ge 0$, un trabajo de alto estrés con ganancia $h_i \ge 0$, o la opción de no trabajar (ganancia 0). La restricción establece que para poder elegir un trabajo de alto estrés en la semana $i$, es obligatorio no haber trabajado en la semana $i-1$. Determinar el valor total máximo de un plan de trabajo válido para las $n$ semanas.

* **Tip (Enfoque Bottom-Up):** Construye la tabla `dp` de tamaño $n+1$ donde `dp[i]` representa el beneficio óptimo acumulado hasta la semana $i$. Casos base: `dp[0] = 0` y `dp[1] = max(e[0], h[0])`. Para cada semana $i$ de $2$ a $n$, se toma el máximo entre: trabajar en bajo estrés / descansar (`dp[i-1] + e[i-1]`) o trabajar en alto estrés habiendo descansado la semana previa (`h[i-1] + dp[i-2]`). Así: `dp[i] = max(dp[i-1] + e[i-1], h[i-1] + dp[i-2])`.
* **Parámetros:**
  - `e` (`list[float]`): Ganancias semanales por optar por trabajos de bajo estrés (longitud $n$).
  - `h` (`list[float]`): Ganancias semanales por optar por trabajos de alto estrés (longitud $n$).
* **Esqueleto de función:**
```python
def max_stress_schedule(e: list[float], h: list[float]) -> float:
    pass
```

---

# Ej N°5: Camino Más Largo en un Grafo Dirigido Acíclico Ordenado (Longest Path in an Ordered DAG)
## Consigna
> Dado un grafo dirigido ordenado $G = (V, E)$ con $n$ vértices $v_1, v_2, \dots, v_n$, con la propiedad de que toda arista $(v_i, v_j) \in E$ cumple que $i < j$, y asegurando que todo vértice distinto de $v_n$ tiene al menos una arista saliente, diseñar un algoritmo para encontrar la longitud (cantidad de aristas) del camino más largo desde $v_1$ hasta $v_n$.

* **Tip (Enfoque Bottom-Up):** Inicializa una tabla `dp` de tamaño $n+1$ con valor `0` para `dp[1]` y `-infinito` para los demás vértices. Recorre cada vértice $u$ de $1$ a $n-1$; si $u$ es alcanzable desde $v_1$, actualiza la distancia a todos sus vecinos salientes $v$: `dp[v] = max(dp[v], dp[u] + 1)`. La respuesta final estará en `dp[n]`.
* **Parámetros:**
  - `n` (`int`): Cantidad total de vértices en el grafo.
  - `edges` (`list[tuple[int, int]]`): Lista de aristas dirigidas de la forma `(u, v)` con $u < v$.
* **Esqueleto de función:**
```python
def longest_path_dag(n: int, edges: list[tuple[int, int]]) -> int:
    pass
```

---

# Ej N°6: Planificación de Ubicación y Mudanza NY/SF (City Relocation Plan)
## Consigna
> Una empresa opera durante un horizonte de $n$ meses. En cada mes $i$, los costos operativos si la sede se encuentra en New York son $N_i$, y si se encuentra en San Francisco son $S_i$. Cada vez que la empresa decide mudar su sede de una ciudad a la otra entre meses consecutivos, debe pagar un costo fijo de mudanza $M$. El plan puede comenzar en cualquier ciudad en el mes 1 sin pagar mudanza. Encontrar el costo operativo total mínimo para los $n$ meses.

* **Tip (Enfoque Bottom-Up):** Define dos arreglos DP: `dp_NY[i]` y `dp_SF[i]`, que almacenan el costo acumulado mínimo finalizando el mes $i$ en NY o SF respectivamente. Caso base: `dp_NY[0] = N[0]`, `dp_SF[0] = S[0]`. Para $i$ de $1$ a $n-1$: `dp_NY[i] = N[i] + min(dp_NY[i-1], M + dp_SF[i-1])` y `dp_SF[i] = S[i] + min(dp_SF[i-1], M + dp_NY[i-1])`. La respuesta es `min(dp_NY[n-1], dp_SF[n-1])`.
* **Parámetros:**
  - `N` (`list[float]`): Costos operativos mensuales al estar basados en New York.
  - `S` (`list[float]`): Costos operativos mensuales al estar basados en San Francisco.
  - `M` (`float`): Costo fijo por realizar una mudanza entre ciudades.
* **Esqueleto de función:**
```python
def min_cost_relocation_plan(N: list[float], S: list[float], M: float) -> float:
    pass
```

---

# Ej N°7: Segmentación de Palabras (Word Segmentation)
## Consigna
> Dada una cadena de caracteres continua $y = y_1 y_2 \dots y_n$ sin espacios y una función $quality(x)$ que evalúa la calidad o validez de cualquier palabra o subcadena $x$, diseñar un algoritmo dinámico que determine una segmentación de $y$ en bloques contiguos de letras que maximice la suma total de las calidades de dichos bloques.

* **Tip (Enfoque Bottom-Up):** Crea una tabla `dp` de tamaño $n+1$ donde `dp[i]` guarda la calidad máxima alcanzada para el prefijo de longitud $i$, $y[:i]$. Inicializa `dp[0] = 0`. Para cada posición $i$ de $1$ a $n$, prueba todas las posibles posiciones de inicio $j$ ($0 \le j < i$) para la última palabra $y[j:i]$ y aplica la recurrencia: `dp[i] = max_{0 <= j < i} (dp[j] + quality(y[j:i]))`.
* **Parámetros:**
  - `y` (`str`): Cadena de texto continua de longitud $n$.
  - `quality` (`Callable[[str], float]`): Función que asigna una puntuación de calidad a una subcadena.
* **Esqueleto de función:**
```python
from typing import Callable

def word_segmentation(y: str, quality: Callable[[str], float]) -> float:
    pass
```

---

# Ej N°8: Formato Estético de Texto / Alineación e Identación (Pretty Printing)
## Consigna
> Dado un texto formado por $n$ palabras de longitudes $L_1, L_2, \dots, L_n$ y un ancho máximo de línea $L$, se busca organizar las palabras en líneas sucesivas de manera que no se dividan palabras entre líneas y se minimice la suma del cuadrado del espacio en blanco sobrante (slack) de todas las líneas.

* **Tip (Enfoque Bottom-Up):** Utiliza un arreglo `dp` de tamaño $n+1$ donde `dp[i]` representa el costo acumulado mínimo de empaquetar las primeras $i$ palabras. Caso base: `dp[0] = 0`. Para cada $i$ de 1 a $n$, evalúa las posibles palabras iniciales $j$ ($1 \le j \le i$) de la última línea: calcula la anchura consumida por el bloque `w[j..i]`. Si no excede $L$, el sobrante es $S = L - \text{ancho}$ y `dp[i] = min_{j} (dp[j-1] + S^2)`.
* **Parámetros:**
  - `words_lengths` (`list[int]`): Longitudes de cada una de las $n$ palabras del texto.
  - `L` (`int`): Ancho máximo en caracteres permitido por cada línea.
* **Esqueleto de función:**
```python
def pretty_printing(words_lengths: list[int], L: int) -> float:
    pass
```

---

# Ej N°9: Compra y Venta Óptima de Acciones en Tiempo Lineal (Single-Transaction Stock Trading)
## Consigna
> Dado un arreglo $p[1..n]$ de precios por acción de una empresa a lo largo de $n$ días consecutivos, encontrar el par de días $(i, j)$ con $j > i$ (compra en día $i$ y venta en día $j$) que maximice la ganancia $p[j] - p[i]$. Si no existiera oportunidad de ganancia positiva durante el periodo, retornar 0. El algoritmo debe ejecutarse en tiempo lineal $O(n)$ usando la lógica de programación dinámica bottom-up.

* **Tip (Enfoque Bottom-Up):** Recorre el arreglo de precios de forma iterativa registrando en todo momento el precio mínimo observado hasta el día actual `min_price` y la ganancia máxima global `max_profit`. En el día $j$, la ganancia si se vende ese día es `p[j] - min_price`. Las reglas de actualización bottom-up en cada paso son: `max_profit = max(max_profit, p[j] - min_price)` y `min_price = min(min_price, p[j])`.
* **Parámetros:**
  - `p` (`list[float]`): Precios diarios de la acción durante los $n$ días.
* **Esqueleto de función:**
```python
def max_stock_profit(p: list[float]) -> float:
    pass
```

---

# Ej N°10: Activación de Pulso Electromagnético EMP contra Robots (EMP Robot Defense)
## Consigna
> En cada segundo $i \in \{1, 2, \dots, n\}$ se detecta la llegada de $x_i$ robots. Se cuenta con un arma EMP que se puede disparar en ciertos segundos. Si han transcurrido $j$ segundos desde el último disparo del EMP, la energía acumulada le permite destruir $\min(x_i, f(j))$ robots en el segundo $i$, donde $f(j)$ es una función de recarga no decreciente. Diseñar un algoritmo bottom-up que maximice la cantidad total de robots destruidos en los $n$ segundos.

* **Tip (Enfoque Bottom-Up):** Define `dp[i]` como el número máximo de robots destruidos en los primeros $i$ segundos, habiendo activado obligatoriamente el EMP en el segundo $i$. Caso base: `dp[0] = 0`. Para cada segundo $i$ de $1$ a $n$, se itera sobre el instante de la activación previa $k$ ($0 \le k < i$): la ventana transcurrida es de $j = i - k$ segundos, obteniendo `dp[i] = max_{0 <= k < i} (dp[k] + min(x[i-1], f(i-k)))`. El valor máximo de la tabla `dp` da la solución óptima.
* **Parámetros:**
  - `x` (`list[int]`): Cantidad de robots que arriban en cada segundo de $1$ a $n$.
  - `f` (`Callable[[int], int]`): Función de recarga de la energía del EMP según el número de segundos transcurridos.
* **Esqueleto de función:**
```python
from typing import Callable

def max_robots_destroyed(x: list[int], f: Callable[[int], int]) -> int:
    pass
```
