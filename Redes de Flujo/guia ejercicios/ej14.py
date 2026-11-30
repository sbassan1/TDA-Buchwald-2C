"""
Se está formando una nueva comisión de actividades culturales de un pueblo. Cada habitante es miembro de 0 o más clubes, y de exactamente 1 partido político. Cada grupo de interés debe nombrar a un representante ante la nueva comisión de actividades culturales, con las siguientes restricciones: cada partido político no puede tener más de n/2 simpatizantes en la comisión, cada persona puede representar a solo un club, cada club debe estar representado por un miembro. Implementar un algoritmo que dada la información de los habitantes (a qué clubes son miembros, a qué partido pertenecen), nos dé una lista de representantes válidos. Indicar y justificar la complejidad del algoritmo implementado.
"""

"""
Tenemos una red donde tenemos:
    - Un sumidero que conecta a
    - n clubes, de los cuales estos conectan con
    - m miembros, de los cuales estan conectados a uno de los
    - p partidos politicos, que conectan a una
    - fuente
"""

# Diccionario: Miembro --> (lista de clubes, part pol)
from Backtracking.grafo import Grafo

def ej15(miembros):

    red = Grafo(False, [])
    s = 's' # Fuente
    t = 't' # Sumidero
    red.agregar_vertice(s)
    red.agregar_vertice(t)

    clubes = set()
    part_pol = set()

    n = len(miembros)

    for miembro in miembros.keys():

        miembro = ('miembro', miembro)
        partido = ('part_pol', miembros[miembro][1])
        red.agregar_vertice(miembro)

        for club in miembros[miembro][0]:
            v_club = ('club', club)
            if club not in clubes:
                clubes.add(club)
                red.agregar_vertice(v_club)
                red.agregar_arista(s, v_club,1)
            red.agregar_arista(v_club, miembro,1)

        if partido not in part_pol:
            part_pol.add(partido)
            red.agregar_vertice(partido)
            red.agregar_arista(partido,t,n//2)

    flujo_max, red_residual = flujo(red,s,t)

    # Si no fue posible asignar todos los representantes
    if flujo_max != len(clubes):
        return -1

    return solucion_reconstruida(red_residual)

def solucion_reconstruida(red_residual, clubes):
    representantes = {}

    for club in clubes:
        v_club = ('club', club)
        for miembro in red_residual.obtener_adyacentes(v_club):
            if red_residual.peso_arista(v_club, miembro) == 0:
                representantes[club] = miembro[1]
                break

    return representantes
