# Ejercicio 1: Independent Set Relajado (Programación Lineal)

**Enunciado:**

> El problema del *Independent Set Relajado* es el mismo problema a *Independent Set*, pero en el cual se permite que hayan para el conjunto seleccionado hasta un máximo de $K$ aristas entre dos vértices que pertenecen al conjunto seleccionado. Importante: no son $K$ adyacentes permitidos por vértice, sino en total $K$ adyacencias que se permiten. Considerar al grafo como no dirigido y que si dos vértices que son adyacentes entre sí están incluídos, estos cuentan 1 vez (no 2, con el ida y vuelta).
> Implementar un modelo de programación lineal que permita obtener un *Independent Set Relajado* de tamaño máximo (el valor de $K$ pueden asumir que está definido en algún lado como una constante). Indicar la cantidad de inecuaciones definidas[cite: 1].

---

## 1. Definición de parámetros y variables

Sea $G = (V, E)$ un grafo no dirigido con conjunto de vértices $V$ (de tamaño $|V|$) y conjunto de aristas $E$. Para cada vértice $i \in V$, denotamos por $N(i) = \{j \in V : \{i, j\} \in E\}$ al conjunto de sus vecinos (adyacentes), y sea $K \in \mathbb{Z}_{\ge 0}$ una constante dada.

* **Variables binarias de selección:**
  $$Y_i \in \{0, 1\}, \quad \forall i \in V$$
  donde $Y_i = 1$ si el vértice $i$ pertenece al conjunto seleccionado, y $Y_i = 0$ en caso contrario.

* **Variables de relajación por vértice:**
  $$\text{Relax}_i \in \mathbb{Z} \quad (\text{o } \text{Relax}_i \in \mathbb{Z}_{\ge 0}), \quad \forall i \in V$$
  que representan la cantidad de relajaciones asociadas a cada vértice $i$.

* **Constante Big-$M$:**
  $$M \ge \max_{i \in V} |N(i)| \quad (\text{por ejemplo, } M = \max_{i \in V} |N(i)| \text{ o } M = |V| - 1)$$

---

## 2. Modelo de Programación Lineal (MILP)

### Función objetivo

$$\max \sum_{i \in V} Y_i$$

### Restricciones (inecuaciones)

1. **Restricción de adyacencia y relajación por vértice:**
   $$Y_i + \sum_{j \in N(i)} Y_j \le 1 + M(1 - Y_i) + \text{Relax}_i, \quad \forall i \in V$$

   * Si $Y_i = 0$, la cota derecha vale $1 + M + \text{Relax}_i$, por lo que la restricción no limita la elección de vecinos.
   * Si $Y_i = 1$, la cota derecha vale $1 + \text{Relax}_i$, permitiendo que haya hasta $1 + \text{Relax}_i$ vértices activos en $\{i\} \cup N(i)$ (es decir, hasta $\text{Relax}_i$ vecinos seleccionados junto con $i$).

2. **Cota global de relajaciones (considerando ida y vuelta):**
   $$\sum_{i \in V} \text{Relax}_i \le 2K$$

   Como cada arista no dirigida $\{u, v\}$ con $Y_u = Y_v = 1$ se contabiliza en ambos sentidos ($u \to v$ y $v \to u$), el total acumulado de relajaciones se acota por $2K$.

3. **No negatividad de las relajaciones (opcional / recomendada):**
   $$\text{Relax}_i \ge 0, \quad \forall i \in V$$

---

## 3. Cantidad de inecuaciones definidas

Sea $n = |V|$ la cantidad de vértices del grafo:

* **Sin** incluir explícitamente $\text{Relax}_i \ge 0$:
  $$\text{Total de inecuaciones} = |V| + 1$$
  ($|V|$ restricciones por vértice más $1$ restricción global $\sum_{i \in V} \text{Relax}_i \le 2K$).

* **Incluyendo** $\text{Relax}_i \ge 0$ para cada $i \in V$:
  $$\text{Total de inecuaciones} = 2|V| + 1$$
  ($|V|$ restricciones por vértice, $1$ restricción global y $|V|$ inecuaciones de no negatividad).