# Ejercicios de División y Conquista - Kleinberg & Tardos (Capítulo 5)

---

# Ej N°1: Entrada pico en un arreglo unimodal
## Consigna
> Se da un arreglo $A$ de $n$ entradas con valores numéricos distintos que es unimodal: existe un índice $p$ entre $1$ y $n$ tal que los valores en las entradas del arreglo aumentan hasta la posición $p$ y luego disminuyen durante el resto del arreglo hasta la posición $n$. Se desea encontrar la entrada pico $p$ leyendo a lo sumo $O(\log n)$ entradas de $A$.

* **parámetros**:
  - `A`: `list[int | float]` - Arreglo unimodal de números reales o enteros distintos.
* **esqueleto de función para rellenar**:
```python
def buscar_pico_unimodal(A: list[int | float]) -> int:
    """
    Encuentra el índice del elemento pico p en un arreglo unimodal A.
    Complejidad de tiempo esperada: O(log n)
    """
    # TODO: Implementar búsqueda binaria / división y conquista
    pass
```

---

# Ej N°2: Maximización de beneficio en compra y venta de acciones
## Consigna
> Se dispone de una secuencia de precios $p(1), p(2), \dots, p(n)$ de una acción en $n$ días consecutivos. Se desea comprar $1.000$ acciones en un día $i$ y venderlas todas en un día posterior $j > i$ para maximizar la ganancia obtenida $p(j) - p(i)$. Diseña un algoritmo de División y Conquista con tiempo de ejecución $O(n \log n)$ que determine los días óptimos $i$ y $j$.

* **parámetros**:
  - `precios`: `list[float]` - Lista con los precios de la acción registrados para cada día $1 \dots n$.
* **esqueleto de función para rellenar**:
```python
def maximo_beneficio_acciones(precios: list[float]) -> tuple[int, int, float]:
    """
    Determina los días (i, j) con i < j que maximizan la ganancia (precios[j] - precios[i]).
    Retorna una tupla (dia_compra, dia_venta, ganancia_maxima).
    Complejidad de tiempo esperada: O(n log n)
    """
    # TODO: Implementar algoritmo de división y conquista
    pass
```

---

# Ej N°3: Mediana de dos bases de datos ordenadas
## Consigna
> Se tienen dos bases de datos independientes, cada una con $n$ valores numéricos ordenados (totalizando $2n$ valores distintos). Las bases de datos solo se pueden consultar mediante operaciones que retornan el $k$-ésimo menor elemento de dicha base de datos en tiempo $O(1)$. Diseña un algoritmo para encontrar la mediana global del conjunto de $2n$ valores (el $n$-ésimo menor elemento) realizando a lo sumo $O(\log n)$ consultas a las bases de datos.

* **parámetros**:
  - `db1_query`: `Callable[[int], float | int]` - Función de consulta que retorna el $k$-ésimo menor valor de la primera BD ($1 \le k \le n$).
  - `db2_query`: `Callable[[int], float | int]` - Función de consulta que retorna el $k$-ésimo menor valor de la segunda BD ($1 \le k \le n$).
  - `n`: `int` - Cantidad de elementos en cada base de datos.
* **esqueleto de función para rellenar**:
```python
from typing import Callable

def mediana_dos_bases_datos(db1_query: Callable[[int], float | int], db2_query: Callable[[int], float | int], n: int) -> float | int:
    """
    Encuentra la mediana del conjunto combinado de 2n elementos.
    Complejidad de tiempo esperada: O(log n) consultas
    """
    # TODO: Implementar búsqueda binaria sobre los rangos de índices
    pass
```

---

# Ej N°4: Conteo de inversiones significativas
## Consigna
> Dada una secuencia de $n$ elementos distintos $a_1, a_2, \dots, a_n$, se define una inversión significativa como un par de índices $i < j$ tal que $a_i > 2 a_j$. Diseña un algoritmo con tiempo de ejecución $O(n \log n)$ para contar el número total de inversiones significativas en la secuencia.

* **parámetros**:
  - `A`: `list[int | float]` - Secuencia de números distintos.
* **esqueleto de función para rellenar**:
```python
def contar_inversiones_significativas(A: list[int | float]) -> tuple[int, list[int | float]]:
    """
    Cuenta la cantidad de pares (i, j) con i < j tales que A[i] > 2 * A[j].
    Retorna una tupla (cantidad_inversiones, arreglo_ordenado).
    Complejidad de tiempo esperada: O(n log n)
    """
    # TODO: Implementar variación de MergeSort con conteo de inversiones significativas
    pass
```

---

# Ej N°5: Detección de tarjetas equivalentes (Tarjeta mayoritaria)
## Consigna
> Se tiene una colección de $n$ tarjetas bancarias sospechosas. Se dispone de un dispositivo de prueba en el que se introducen dos tarjetas y determina en tiempo $O(1)$ si son equivalentes (pertenecen a la misma cuenta) o no. Diseña un algoritmo con tiempo de ejecución $O(n \log n)$ que determine si existe una cuenta que posea estrictamente más de $n/2$ tarjetas equivalentes en la colección, y en caso afirmativo devuelva una tarjeta representativa de esa cuenta.

* **parámetros**:
  - `tarjetas`: `list[Any]` - Lista de elementos/objetos que representan las tarjetas.
  - `probar_equivalencia`: `Callable[[Any, Any], bool]` - Función que toma dos tarjetas y devuelve `True` si son equivalentes.
* **esqueleto de función para rellenar**:
```python
from typing import Callable, Any

def buscar_tarjeta_mayoritaria(tarjetas: list[Any], probar_equivalencia: Callable[[Any, Any], bool]) -> Any | None:
    """
    Determina si existe una tarjeta cuya clase de equivalencia tenga tamaño mayor a n/2.
    Retorna una tarjeta representativa de la cuenta mayoritaria o None si no existe.
    Complejidad de tiempo esperada: O(n log n)
    """
    # TODO: Implementar algoritmo de división y conquista
    pass
```

---

# Ej N°6: Cálculo de fuerza electrostática neta en $n$ partículas
## Consigna
> Se tienen $n$ partículas ubicadas en una línea en las posiciones $1, 2, \dots, n$, con cargas conocidas $q_1, q_2, \dots, q_n$. La fuerza electrostática neta ejercida sobre la partícula $j$ viene dada por $F_j = \sum_{i < j} \frac{C q_i q_j}{(j - i)^2} - \sum_{i > j} \frac{C q_i q_j}{(j - i)^2}$. Diseña un algoritmo eficiente con tiempo de ejecución $O(n \log n)$ que calcule los valores de fuerza $F_j$ para todas las partículas $j = 1 \dots n$ formulando el problema como una convolución de vectores e implementando la Transformada Rápida de Fourier (FFT).

* **parámetros**:
  - `cargas`: `list[float]` - Lista con las cargas de las $n$ partículas.
  - `C`: `float` - Constante electrostática de Coulomb (por defecto $1.0$).
* **esqueleto de función para rellenar**:
```python
def calcular_fuerzas_electrostaticas(cargas: list[float], C: float = 1.0) -> list[float]:
    """
    Calcula la fuerza neta Fj para cada partícula j en O(n log n) utilizando FFT.
    Retorna una lista con las fuerzas netas calculadas para cada posición.
    Complejidad de tiempo esperada: O(n log n)
    """
    # TODO: Formular vectores para convolución y aplicar FFT/IFFT
    pass
```

---

# Ej N°7: Eliminación de superficies ocultas (Líneas visibles)
## Consigna
> Dada una colección de $n$ líneas no verticales en el plano, expresadas como $y_i = a_i x + b_i$, se dice que una línea es visible si existe al menos una coordenada $x$ tal que la línea tiene un valor $y$ strictly mayor que el de todas las demás líneas en ese $x$. Diseña un algoritmo con tiempo de ejecución $O(n \log n)$ que devuelva el conjunto de todas las líneas visibles.

* **parámetros**:
  - `lineas`: `list[tuple[float, float]]` - Lista de tuplas `(a_i, b_i)` representando la pendiente $a_i$ e intersección $b_i$ de cada línea.
* **esqueleto de función para rellenar**:
```python
def obtener_lineas_visibles(lineas: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """
    Determina la envolvente superior de un conjunto de n líneas no verticales.
    Retorna la lista de líneas visibles ordenadas de izquierda a derecha.
    Complejidad de tiempo esperada: O(n log n)
    """
    # TODO: Ordenar por pendiente y construir la envolvente superior (División y Conquista)
    pass
```

---

# Ej N°8: Mínimo local en un árbol binario completo
## Consigna
> Se da un árbol binario completo $T$ con $n = 2^d - 1$ nodos. Cada nodo $v$ posee una etiqueta numérica distinta $x_v$. Un nodo $v$ es un mínimo local si $x_v < x_w$ para todos los nodos $w$ vecinos de $v$ (conectados por una arista en $T$). Muestra cómo encontrar un mínimo local en $T$ realizando a lo sumo $O(\log n)$ sondajes (consultas) a los valores de los nodos.

* **parámetros**:
  - `obtener_valor`: `Callable[[Any], float | int]` - Función que devuelve la etiqueta numérica $x_v$ del nodo $v$.
  - `obtener_vecinos`: `Callable[[Any], list[Any]]` - Función que devuelve la lista de vecinos (padre e hijos) del nodo $v$.
  - `raiz`: `Any` - Referencia al nodo raíz del árbol binario completo.
* **esqueleto de función para rellenar**:
```python
from typing import Callable, Any

def encontrar_minimo_local_arbol(obtener_valor: Callable[[Any], float | int], obtener_vecinos: Callable[[Any], list[Any]], raiz: Any) -> Any:
    """
    Encuentra un nodo que sea mínimo local en el árbol binario completo.
    Complejidad de tiempo esperada: O(log n) consultas/sondajes
    """
    # TODO: Inspeccionar el nodo actual y sus vecinos; descender hacia el menor vecino
    pass
```

---

# Ej N°9: Mínimo local en una rejilla de $n \times n$
## Consigna
> Se da una rejilla (grid) de $n \times n$ nodos (total $n^2$ nodos), donde cada nodo $(i, j)$ tiene asignada una etiqueta numérica distinta. Dos nodos son vecinos si comparten un borde. Un nodo es un mínimo local si su valor es estrictamente menor que el de todos sus vecinos adyacentes. Diseña un algoritmo que encuentre un mínimo local realizando a lo sumo $O(n)$ consultas/sondajes a los valores de la rejilla.

* **parámetros**:
  - `grid`: `list[list[float | int]]` - Matriz de tamaño $n \times n$ con números reales o enteros distintos.
* **esqueleto de función para rellenar**:
```python
def encontrar_minimo_local_grid(grid: list[list[float | int]]) -> tuple[int, int]:
    """
    Encuentra las coordenadas (fila, columna) de un mínimo local en una rejilla n x n.
    Complejidad de tiempo esperada: O(n) sondajes
    """
    # TODO: Encontrar el mínimo en la columna media y fila media; recurrir en el subcuadrante correspondiente
    pass
```
