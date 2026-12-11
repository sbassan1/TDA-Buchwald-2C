"""
Ejercicio 2:
Supermercados NocheB ofrece una super promoción: por cada grupo de k productos, el producto de menor precio del grupo es gratis. Cada cliente puede agrupar los productos como desee para aplicar la promoción, siempre que cada grupo sea de k de estos (ni más, ni menos). Lidia quiere comprar n productos específicos (siendo n múltiplo de k, por simplificación). Implementar un algoritmo greedy que reciba la lista de productos (que tienen precio y nombre) que Lidia desea comprar, el valor de k y devuelva cómo deben ser los grupos para que Lidia pague el menor dinero posible.

Este problema puede resolverse de forma óptima, y se espera que así se resuelva. ¿El algoritmo da siempre la
solución óptima? Si lo hace, justificar. Si no lo es, dar un contraejemplo. Justificar por qué es un
algoritmo Greedy. Indicar y justificar la complejidad.
"""

def ej2(lista, k):
    n = len(lista)
    lista = sorted(lista, key=lambda x:x[0], reverse=False) # Ordenar precios de mayor a menor 
    sol = []    
    act = []    
    
    for i in range(n):
        act.append(lista[0]) # Llenamos el elemento al grupo actual
        if i % k == 0: # Si tenemos el k-esimo producto en un grupo actual
            sol.append(act) # Agregamos el grupo a la solucion
            act = [] # Vaciamos el grupo actual a uno vacio
            
    return sol 

"""
Es optimo? Si, cuando ordenamos la lista de elementos por sus valores de mayor a menor aseguramos que al elegir cada k-esimo producto este tenga el mayor valor posible a ahorrar, maximizando el ahorro total de la solucion ya que tendremos los productos gratis con mayor valor posible.

Es greedy? El algoritmo es greedy, ya que en cada paso del algortimo tenemos un optimo local y una decision local que no toma en cuenta estados futuros, tenemos la decision local de tomar el siguiente elemento en la lista siempre, esto nos lleva a un optimo local que es el unico estado que tomamos en cuenta. 

La complejidad es O(n log n): Esto es debido a que ordenar la lista de elementos por tupla es O(N log N), y luego iterar por los elementos de la lista O(N) y adentro del loop hacemos operaciones atomicas O(1) como agregar a una lista en python. 
    Por consecuente, tendremos al final una complejidad temporal de O(N*log(N) + N) === O(N log(N)).

La complejidad espacial es O(N), ya que la memoria utilizada es una lista de elementos que como mucho contendra las N tuplas en total en listas separadas.
"""
