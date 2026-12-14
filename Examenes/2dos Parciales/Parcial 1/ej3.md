# Ejercicio 3

> El problema de Camino Hamiltoniano con inicio y fin es el siguiente: Dado un grafo, un vértice de inicio y otro de fin, ¿existe un camino Hamiltoniano dentro del grafo que empiece en el vértice de inicio y termine en el vértice de fin?

> Demostrar que el problema de Camino Hamiltoniano con inicio y fin es un problema NP-Completo. Recomendamos recordar que el problema de Camino Hamiltoniano es un problema NP-Completo.

## Verificador (Probar que Camino Hamiltoneano con inicio y fin es NP)

Verificar que un camino es hamiltoneano con principio y fin se puede lograr de la siguiente forma:

1. Recibimos como certificado una secuencia de vértices $(s = v_1, v_2, \dots, v_k = t)$.
2. Verificamos que la secuencia tenga exactamente $|V|$ vértices.
3. Verificamos que empiece en el vértice de inicio $s$ y termine en el vértice de fin $t$.
4. Verificamos que no haya vértices repetidos y que aparezcan todos los vértices de $G$ (por ejemplo, usando un set).
5. Verificamos que para cada $i$, el par $(v_i, v_{i+1})$ sea una arista de $G$, consultando la lista de adyacencia.

La complejidad de esta verificación es $O(V + E)$: recorremos la secuencia una vez ($O(V)$) y por cada paso chequeamos la adyacencia contra la lista de vecinos (a lo sumo $O(\deg(v))$, y sumando sobre todos los vértices da $O(E)$).

El verificador es polinomial, entonces el problema está en NP.

## Reducción (Probar que Camino Hamiltoneano con inicio y fin es NP-Hard)

Voy a utilizar el problema de Camino Hamiltoneano (sin inicio ni fin), que sabemos que es NP-Completo, para probar que Camino Hamiltoneano con inicio y fin es NP-Hard.

### Construcción

Dada una instancia $G = (V, E)$ de Camino Hamiltoneano, construimos una instancia $(G', s, t)$ de Camino Hamiltoneano con inicio y fin así:

- Agregamos dos vértices nuevos $s$ y $t$.
- Conectamos $s$ con todos los vértices de $V$.
- Conectamos $t$ con todos los vértices de $V$.
- No conectamos $s$ con $t$.
- Conservamos todas las aristas originales de $G$.

Formalmente:

$$V' = V \cup \{s, t\}$$

$$E' = E \cup \{(s,v), (v,t) \mid v \in V\}$$

La instancia de Camino Hamiltoneano con inicio y fin es $(G', s, t)$.

La construcción es polinomial: se agregan $2$ vértices y $2|V|$ aristas, es decir, $O(V)$.

### Prueba de equivalencia

**Ida:** Si $G$ tiene un camino hamiltoneano $v_1, v_2, \dots, v_n$, entonces en $G'$ existe el camino:

$$s, v_1, v_2, \dots, v_n, t$$

que es hamiltoneano y empieza en $s$, termina en $t$.

**Vuelta:** Si $G'$ tiene un camino hamiltoneano de $s$ a $t$, como $s$ y $t$ son los extremos y solo se conectan con vértices originales de $V$, el camino debe ser de la forma:

$$s, v_1, v_2, \dots, v_n, t$$

donde $v_1, \dots, v_n$ son todos los vértices de $V$. Entonces $v_1, v_2, \dots, v_n$ es un camino hamiltoneano en $G$.

Por lo tanto:

$$G \text{ tiene camino hamiltoneano} \iff G' \text{ tiene camino hamiltoneano de } s \text{ a } t$$

Entonces:

$$\text{Camino Hamiltoneano} \le_p \text{Camino Hamiltoneano con inicio y fin}$$

Como Camino Hamiltoneano es NP-Completo, la variante con inicio y fin es NP-Hard.

## Conclusión

Como el problema está en NP y es NP-Hard, entonces **Camino Hamiltoneano con inicio y fin es NP-Completo**.