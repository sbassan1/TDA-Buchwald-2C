

# Ejercicio 7:

> El problema de 3-Coloreo con permitidos (3CP) se define como: Dado un grafo y una lista para cada vértice
Listu(v) c {rojo, verde, azul} de colores disponibles para ese vértice, ¿es posible pintar a cada uno de sus
vértices con uno de sus colores válidos de tal forma que ningún vértice coincida en color con uno de sus
adyacentes? Demostrar que 3-Coloreo con permitidos es un problema NP-Completo.


## Verificador (Probar que 3CP es NP)
El problema de 3-coloreo con permitidos se puede verificar con un BFS o lista de adyacencias, donde cada vertice verfica que sus vecinos, no tengan el mismo color que él.

Verificador:
    - Iterar por la lista de adyacencias con ciertas pautas:
        - El vertice elegido debe tener uno de los tres colores
        - Cada vecino del vertice debe ser de uno de los dos colores restantes a él

La complejidad es de $O(V+E)$

## Reduccion (Probar que 3CP es NP-Hard)

Voy a utilizar el problema de 3-Coloreo (que ya se sabe que es NP-C), vamos a usar una instancia de 3C para resolver otra de 3CP. Dada una instancia de 3-Coloreo, construimos una instancia de 3CP así:

- Usamos el mismo grafo G, del 3-Coloreo
- Utilizamos tres colores { Rojo, Verde, Azul}
- Para cada vertice $v \in V$, definimos : $ adyacentes(v) \in \{Rojo, Verde, Azul\}$, es decir cada vecino pertenece a un color permitido

La construccion es polinomial, solo hay que copiar el grafo y asignar la misma lista a todos los vértices $O(V+E)

## Prueba de equivalencia

Ida: Si G es 3-Coloreable, con una lista de colores (${Rojo, Verde, Azul}$), entonces existe un coloreo valido para los colores del 3CP.

Vuelta: Si un grafo de 3CP es valido con una lista de colores con (${Rojo, Verde, Azul}$), entonces G tadrá una asignacion valida para 3-Coloreo en los cuales se deben usar (${Rojo, Verde, Azul}$).

G es 3-coloreable⟺(G,{Lista(v)}) es instancia sıˊ de 3CP

Como 3-Coloreo $\leq_{p}$ ​3CP, y demostramos que 3CP es NP-Hard

## Conclusion
Como tenemos que es NP y NP-Hard entonces 3-Coloreo Permitido es NP-Completo