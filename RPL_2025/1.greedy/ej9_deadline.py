"""
================================================================================
CONSIGNA: MINIMIZACIÓN DE LA LATENCIA MÁXIMA (SCHEDULING)
================================================================================
Se tiene un conjunto de tareas, cada una con una duración (T) y una fecha límite 
o deadline (D). Las tareas pueden realizarse en cualquier orden, una después de 
otra, sin interrupciones.

DEFINICIONES:
1. Tiempo de Finalización (F_i): Es el momento en que termina la tarea i. 
   F_i = Tiempo_actual_de_inicio + T_i.
2. Latencia (L_i): Si una tarea termina después de su deadline, la latencia es 
   L_i = F_i - D_i. Si termina antes o justo a tiempo, L_i = 0.
3. Objetivo: Encontrar un orden de ejecución que MINIMICE la latencia máxima 
   detectada entre todas las tareas.

PREGUNTAS TEÓRICAS A RESPONDER:
1. ¿Cuál es la complejidad temporal del algoritmo? Justificar según los pasos.
2. ¿Por qué este algoritmo se clasifica como Greedy (Ávido)?
3. ¿Garantiza siempre la solución óptima? Justificar brevemente (Pista: Regla de 
   Earliest Deadline First).

ENTREGA:
Un arreglo de tuplas donde cada tupla sea (duración_tarea, latencia_resultante).
================================================================================
"""

def minimizar_latencia(L_deadline, T_tareas):
    """
    Calcula el orden de ejecución óptimo para minimizar la latencia máxima.

    Parámetros:
    -----------
    L_deadline : list[int]
        Lista con los deadlines de cada tarea.
    T_tareas : list[int]
        Lista con las duraciones de cada tarea.

    Retorna:
    --------
    list[tuple]
        Lista de tuplas (duración, latencia) en el orden de ejecución decidido.
    """
    
    # TIP: El primer paso es unificar los datos (duración y deadline) y elegir 
    # un criterio de ordenamiento que sea "ambicioso" para reducir el retraso.
    
    pass

# Complejidad: 
# Justificación de Optimalidad:
# ¿Por qué es Greedy?: