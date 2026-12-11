"""
Ejercicio 6:
Una familia de k conejos vive en una pradera representada como una grilla de n x n. Las celdas pueden estar
libres, tener una piedra muy alta (que los conejos no pueden saltar) o tener una madriguera. En total hay
también k madrigueras, y cualquier conejo puede refugiarse en cualquiera de ellas, y que tiene capacidad de
albergar a un conejo. Una tarde, una manada de zorros rodea la pradera y empieza la cacería. Cualquier conejo
que no logre meterse en una madriguera terminará como puchero para los zorros.

Cada conejo puede moverse a cualquiera de las 8 celdas vecinas (horizontal, vertical o diagonal) que no tenga
piedra. La manada caza por el olfato. Una celda por la que pasó un solo conejo deja un rastro débil que los
zorros no logran seguir, pero si dos conejos pasan por la misma celda, el rastro es tan fuerte que los zorros
podrán rastrearlos (y ¡zas!, puchero de conejo). Por eso los recorridos de los conejos no pueden compartir
ninguna celda, tampoco la de partida ni la de llegada. Cuando un conejo pisa una madriguera, entra y termina su
recorrido. Ningún conejo puede atravesar una madriguera.

Implementar, utilizando redes de flujo, una función que reciba los datos de la pradera con el valor de n, las
posiciones iniciales de cada conejo, las posiciones de las madrigueras, y las piedras, y determine si todos
pueden escapar a una madriguera. Solo necesitan determinar si es posible. En caso de no ser posible, dar un
listado de los conejos que no podrían escapar, tal que la longitud de dicho listado sea mínima. Indicar y
justificar la complejidad del algoritmo implementado, en función de las variables del problema.
"""


"""
Implementamos el modelo de esta manera:

Tendremos un vertice fuente 's' y un vertice sumidero 't',

Primero porcCada posicion de la pradera crearemos dos vertices: v_in y v_out, conectados con una arista de peso 1 (ya que no queremos que conejos pasen más de una vez por cada posicion)

Luego, iterando por las pos de pos_con, pos_mad y pos_pie:

- Si una posicion es una piedra, entonces los vertices v_in, v_out, serán eliminados (o no tomados en cuenta al crear los vertices).
- Si una posicion es el inicial para un conejo, entonces conectaremos de la fuenta una arista de peso 1 al vertice v_in.
- Si una posicion es una madriguera, entonces lo que haremos es solamente conectar del v_out de la posicion el vertice sumidero.

De luego, conectaremos las aristas de coneccion de cada posicion con otra, conectando cada v_out de cada pos, a un v_in de las posiciones vecinas en las 8 direcciones (arriba, abajo, izq, der, diagonales) con peso 1, tomando en cuenta que si es piedra, no existen los vertices y si es madriguera no conctamos nada de su v_out (ya que una vez tocamos la madriguera queremos que vaya directo al sumidero)


Una vez esto, tendremos una red de flujo que representa la pradera para nuestro problema, haremos ford-fulkerson y obtendremos el flujo_max al sumidero, si la cantidad de flujo es igual a la cantidad de posiciones de los conejos entonces todos los conejos llegaron a una madriguera. Si no, para obtener la pos de los que faltan, buscaremos por cada pos_con en la red residual, si el flujo residual a la fuente es 1, entonces se lo comieron a ese :sadface:

"""

from Backtracking.grafo import Grafo

def ej6(n, pos_con, pos_mad, pos_pie):
    
    red = Grafo(False, [])
    s = 's'
    t = 't'
    red.agregar_vertice(s)
    red.agregar_vertice(t)

    pos_con = list(pos_con)
    pos_mad = set(pos_mad)
    pos_pie = set(pos_pie)

    # O(N^2)
    for i in range(n):
        for j in range(n):
            if (i, j) in pos_pie:
                continue

            c_in  = ('c_in',  (i, j))
            c_out = ('c_out', (i, j))
            red.agregar_vertice(c_in)
            red.agregar_vertice(c_out)
            red.agregar_arista(c_in, c_out, 1)

            if (i, j) in pos_con:
                red.agregar_arista(s, c_in, 1)

            if (i, j) in pos_mad:
                red.agregar_arista(c_out, t, 1)

    dirs = [(-1,-1), (-1,0), (-1,1),
            ( 0,-1),         ( 0,1),
            ( 1,-1), ( 1,0), ( 1,1)]

    # O(N^2)
    for i in range(n):
        for j in range(n):
            if (i, j) in pos_pie:
                continue
            if (i, j) in pos_mad:
                continue  # una madriguera no se atraviesa

            c_out = ('c_out', (i, j))
            # O(8) == O(1)
            for di, dj in dirs:
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < n and (ni, nj) not in pos_pie:
                    d_in = ('c_in', (ni, nj))
                    red.agregar_arista(c_out, d_in, 1)

    # O(N*E) >> O(N^2)
    dicc_flujo, red_res = flujo(red, s, t)

    if dicc_flujo[t] == len(pos_con):
        return True

    conejos_devorados = []
    for pos in pos_con:
        if dicc_flujo[('c_in', pos)] == 0:
            conejos_devorados.append(pos)
    return conejos_devorados
