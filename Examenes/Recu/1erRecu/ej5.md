# Ejercicio 5:
> En una cátedra de FIUBA hay sobrepoblación de alumnos por lo que, para no saturar a los docentes, se decidió que los grupos conformados de TPs no tengan un límite de integrantes. Ante la poca comunicación entre alumnos, estos propusieron una serie de grupos G_i con los integrantes correspondientes u_j (n grupos en total, m alumnos en total), pero en muchos casos hay alumnos con entradas repetidas. Es decir, un mismo alumno que aparece en diferentes grupos, y esto pasa con múltiples alumnos. No debe permitirse la conformación de grupos que hagan que cualquier alumno pertenezca a más de un grupo.

> Implementar, por programación lineal, un modelo que permita determinar la cantidad mínima de grupos a conformar de los informados, de tal forma que todos los m alumnos estén asociados a algún grupo, y que los grupos aceptados no admitan repeticiones de integrantes (es decir, la intersección entre éstos debe ser vacía), siempre que esto sea posible. Indicar la cantidad de inecuaciones definidas.

## Constantes:

- $G_i$ = Grupo i
- $u_j$ = alumno j
- m : cantidad alumnos
- n : cantidad de grupos originales

- $a_{i,j}$ : Constante que nos dice si el alumno j esta en el $G_i$

## Variable de decision:

- $Y_i$ : indica si el grupo $G_i$ es elegido.

## Funcion objetivo:

Queremos minimizar la cantidad de grupos validos en total

$$\sum_{i=0}^{n} Y_i $$

## Restricciones:

Para todos los alumnos j, vemos si en cada grupo elegido lo contiene. Esto nos deja como consecuencia que los alumnos no se repitan entre sí (solo pertenezcan a un grupo que sea valido)

$$\sum_{i=1}^{n} a_{i,j} * Y_i = 1 \quad \forall j \in \{1,..,m\}$$

Definicion de $Y_i$

$$Y_i \in \{0,1\} \quad \forall i \in \{1,..,n\}$$

---