"""
En un hospital, se tiene un conjunto de médicos y un conjunto de pacientes. Cada médico tiene un horario con franjas horarias disponibles para citas médicas y su área de especialidad, y cada paciente tiene sus franjas horaria disponibles para ir al médico, junto con la información de qué tipo de especialidad requiere. Nuestro objetivo es emparejar médicos con pacientes de manera que se maximice el número total de citas médicas programadas. Se puede asumir que cada visita médica dura una cuota de tiempo fija, y que los pacientes pueden ser a priori atendidos por cualquier médico que coincida con el área de especialidad que requieren. Implementar un algoritmo que resuelva dicho problema de manera eficiente. Indicar y justificar la complejidad del algoritmo implementado.

---

Modelado de la Red de Flujo:
1. Fuente (s) y Sumidero (t):
   - Una fuente `s` conectada a todos los pacientes.
   - Un sumidero `t` conectado desde todas las "franjas horarias de los médicos".

2. Vértices y Capacidades:
   - ($P_i$): Arista desde `s` con capacidad `1` (asumiendo que cada paciente busca 1 cita, o `k` si requiere múltiples).
   - **Franjas horarias de médicos ($M_{d, h}$)**: Cada médico `d` en cada franja horaria disponible `h` es un nodo con capacidad `1` hacia el sumidero `t` (garantizando que un médico no sea doblemente agendado en la misma hora).
   - **Compatibilidad Paciente -> Médico/Horario**: Si el paciente `i` requiere la especialidad del médico `d` y sus horarios disponibles coinciden en la franja `h`, se agrega una arista dirigida desde el nodo del paciente `i` hacia el nodo de la franja horaria `M_{d, h}` con capacidad `1`.

Complejidad:
Utilizando el algoritmo de Dinic, la complejidad temporal es $O(V^2 E)$, donde:
- $V$ (Vértices) está acotado por $O(P + D \cdot H)$, siendo $P$ la cantidad de pacientes, $D$ la cantidad de médicos y $H$ el promedio de franjas horarias por médico.
- $E$ (Aristas) está acotado por $O(P \cdot D \cdot H)$ en el peor caso (si todos los pacientes coinciden con todos los médicos en todas sus franjas).
En la práctica, para redes unitarias como esta (bipartitas con capacidades 1), Dinic corre extremadamente rápido en $O(E \sqrt{V})$.
"""


from Backtracking.grafo import Grafo

def programar_citas(medicos, pacientes):
    """
    medicos: lista de dicts -> {'id': str/int, 'especialidad': str, 'horarios': set/list}
    pacientes: lista de dicts -> {'id': str/int, 'especialidad': str, 'horarios': set/list}
    """
    red = Grafo(True, [])
    s = "S"
    t = "T"

    # 1. Conectar Fuente -> Pacientes
    for p in pacientes:
        p_id = f"P_{p['id']}"
        red.agregar_arista(s, p_id, 1)

        # 2. Conectar Paciente -> Franja Horaria del Médico compatible
        for m in medicos:
            if m['especialidad'] == p['especialidad']:
                # Horarios comunes
                horarios_comunes = set(p['horarios']).intersection(set(m['horarios']))
                for h in horarios_comunes:
                    m_slot = f"M_{m['id']}_H_{h}"
                    red.agregar_arista(p_id, m_slot, 1)

    # 3. Conectar Franja Horaria del Médico -> Sumidero
    for m in medicos:
        for h in m['horarios']:
            m_slot = f"M_{m['id']}_H_{h}"
            red.agregar_arista(m_slot, t, 1)

    # Calcular flujo máximo (número óptimo de citas)
    max_citas, red_residual = flujo(s, t)
    return max_citas
