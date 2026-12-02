
"""
2. El Lunatico sigue con sus fechorías, y ha entrado en una antigua mansión para robar unas joyas.
Después de encontrarlas, escucha que el jefe de guardia ha descubierto el robo y decide escapar.
El jefe de guardia sabe en qué habitación se encuentra el ladrón, pero no sabe qué camino elegirá
para salir de la mansión. La mansión tiene varios pasillos y puertas que conectan sus distintas
habitaciones. El jefe de guardia cuenta con un listado de pasillos, zonas y habitaciones de la
mansión, y otra de puertas y conexiones de un pasillo/zona/habitación a otro de estos, así como la
habitación de las joyas. El ladrón puede elegir cualquier camino que lo lleve de la habitación de
las joyas a la zona “exterior” de la mansión. El jefe de guardia dispone de suficientes guardias
como para custodiar determinadas conexiones y/o puertas. Si una conexión o puerta está custodiada,
el ladrón será atrapado necesariamente si intenta atravesarla. Un guardia puede custodiar cualquier
conexión o puerta de manera indistinta, aunque cada guardia puede custodiar un máximo de una.

Utilizando redes de flujo, implementar una función
custodia(lugares, puertas_conexiones, hab_joyas, zona_exterior) que determine qué
puertas/conexiones debe custodiar el jefe de guardia para garantizar que el ladrón sea atrapado
(no importa el camino que elija, incluso si fuera capaz de saber dónde están los guardias),
utilizando la menor cantidad de guardias posibles (para no desorganizar el operativo de seguridad
usual). Analizar la complejidad del algoritmo, en función de las variables del problema.
"""

from collections import deque
from grafo import Grafo


# No lo usamos en el ejercicio
def reconstruir_camino(padres, origen, destino):
    """Reconstruye el camino desde origen hasta destino a partir de padres."""
    camino = []
    actual = destino
    while actual is not None:
        camino.append(actual)
        if actual == origen:
            break
        actual = padres.get(actual)

    if not camino or camino[-1] != origen:
        return []

    camino.reverse()
    return camino


def _obtener_conjunto_a(red_residual, origen):
    """
    Calcula el conjunto A (alcanzables desde origen en la red residual)
    usando una cola (BFS).
    """
    conjunto_a = {origen}
    cola = deque([origen])

    while cola:
        actual = cola.popleft()
        for vec in red_residual.adyacentes(actual):
            if vec not in conjunto_a and red_residual.peso_arista(actual, vec) > 0:
                conjunto_a.add(vec)
                cola.append(vec)

    return conjunto_a


def custodia(lugares, puertas_conexiones, hab_joyas, zona_exterior):
    """
    Determina qué conexiones/puertas custodiar con la menor cantidad de guardias
    usando la función flujo(red, fuente, sumidero) y su red residual.
    """
    if hab_joyas == zona_exterior:
        return []

    red = Grafo(dirigido=True)
    for lugar in lugares:
        red.agregar_vertice(lugar)

    conexiones_unicas = []
    vistas = set()
    for u, v in puertas_conexiones:
        par = tuple(sorted((u, v), key=str))
        if par not in vistas and u != v:
            vistas.add(par)
            conexiones_unicas.append((u, v))
            # Ida y vuelta con capacidad 1
            red.agregar_arista(u, v, peso=1)
            red.agregar_arista(v, u, peso=1)

    _, red_residual = flujo(red, hab_joyas, zona_exterior)

    conjunto_a = _obtener_conjunto_a(red_residual, hab_joyas)

    return [
        (u, v)
        for u, v in conexiones_unicas
        if (u in conjunto_a and v not in conjunto_a)
        or (v in conjunto_a and u not in conjunto_a)
    ]