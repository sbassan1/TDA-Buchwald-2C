"""
Se tiene una colección de n libros con diferentes espesores, que pueden estar entre 1 y n (valores no necesariamente enteros). Tu objetivo es guardar esos libros en la menor cantidad de cajas. Todas las cajas disponibles son de la misma capacidad L (se asegura que L≥n). Obviamente, no podés partir un libro para que vaya en múltiples cajas, pero sí podés poner múltiples libros en una misma caja, siempre y cuando los espesores no superen esa capacidad L. Implementar un algoritmo Greedy que obtenga las cajas, tal que se minimicen la cantidad de cajas a utilizar. Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy. ¿El algoritmo propuesto encuentra siempre la solución óptima? Justificar. ¿Qué cambios aplicarías si supieras que los espesores sólo fueran números enteros de un rango acotado? Describir cómo afecta a la complejidad, y a su optimalidad.
"""

# Tenemos libros entre 1 y n espesor, tenemos que guardarlos en cajas de L capacidad

# Libros : lista espesor
# L: espacio por cada caja
def cant_min_cajas(libros, L):

    libros = sorted(libros, reverse=True) # Ordenamos los espesores de mayor a menor
    cajas = []

    # Por cada espesor de libro
    for espesor in libros:

        asignado = False # Libro fue asignado a una caja?

        for caja in cajas: # Iteramos por cada caja
            if sum(caja) + espesor <=L: # Si queda espacio disponible en una caja lo acomodamos
                caja.append(espesor)
                asignado = True
                break # Si ya quedo asignado salimos de las cajas asi no duplicamos libros

        if not asignado and espesor <= L: # Si no hubo caja a asginar la creamos
            cajas.append([espesor])

    return cajas

"""
No, no es optimo, es un problema NP-Hard como el Bin-Packing. Esta estrategia greedy es aproximada. Es greedy ya que siempre intenta encontrar un optimo local en cada paso. Coloca un libro en la primera caja disponible sin evaluar si ese estado es el optimo para el futuro.

La complejidad es O(n log n). El sorting de los espesores es O(n log n).

Luego iterar por cada caja es O(n) y dentro de ella iterar por cada caja es teoricamente O(n), pero al haber N cajas estariamos en un caso donde cada caja tiene un elemento! Por lo tanto su complejidad es acotada a O(1), sin mencionar que al hallar un elemento salimos del loop. O(N).
"""