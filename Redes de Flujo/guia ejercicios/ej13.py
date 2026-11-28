"""
Carlos tiene un problema: sus 5 hijos no se soportan. Esto es a tal punto, que ni siquiera están dispuestos a caminar juntos para ir a la escuela. Incluso más: ¡tampoco quieren pasar por una cuadra por la que haya pasado alguno de sus hermanos! Sólo aceptan pasar por las esquinas, si es que algún otro pasó por allí. Por suerte, tanto la casa como la escuela quedan en esquinas, pero no está seguro si es posible enviar a sus 5 hijos a la misma escuela. No se puede asumir que la ciudad tenga alguna forma en específico, por ejemplo, no hay que asumir que todas las calles sean cuadradas. Utilizando lo visto en la materia, formular este problema y resolverlo. Indicar y justificar la complejidad del algoritmo.
"""

"""
Tenemos un cuadras y esquinas, cada esquina va a ser un vertice y cada cuadra una arista (a,b) de peso 1.

Quieremos saber si todos los hermanos pueden encontrar un camino separado cada uno a la escuela,
Tenemos una fuente (La casa de los chicos) y un sumidero (La escuela).

Lo que vamos a hacer es primero verificar que el vertice de la 'casa' tiene suficientes cuadras para sus 5 hijos (Ergo si no tiene >= 5 adjacentes no será posible siquiera salir de la primera cuadra de la casa sin repetir) y hacemos lo mismo con la esquina de la escuela, luego aplicamos flujo y con ello tendrémos el flujo de la esquina de la escuela, si esta es >= 5 entonces tendremos 5 caminos distintos a la escuela que no repitan cuadras.
"""

from Backtracking.grafo import Grafo

# La funcion flujo funciona con ford-fulkerson, por lo cual debe adherir con
# las condiciones de ford-fulkerson

# Input: lista de cuadras, lista de tuplas de cuadras, vertice 'casa', vertice 'escuela'
def encontrar_caminos_distintos(cuadras, esquinas, casa, escuela):
    red = Grafo(True, [])

    for esquina in esquinas:
        red.agregar_vertice(esquina)

    for a, b in cuadras:
        red.agregar_arista(a, b, 1)
        red.agregar_arista(b, a, 1)

    if len(red.adyacentes(casa)) < 5:
        return False

    entrantes_escuela = sum(1 for u in esquinas if red.estan_unidos(u, escuela))
    if entrantes_escuela < 5:
        return False

    flujo_max, red_residual = flujo(red, casa, escuela)

    return flujo_max >= 5