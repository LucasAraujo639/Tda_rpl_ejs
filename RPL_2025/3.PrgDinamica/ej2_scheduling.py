"""
================================================================================
CONSIGNA: WEIGHTED INTERVAL SCHEDULING (PROGRAMACIÓN DINÁMICA)
================================================================================
Se dispone de una sala para dictar charlas. Cada charla tiene un horario de 
inicio (s), un horario de fin (f) y un valor de ganancia (v). El objetivo es 
seleccionar el subconjunto de charlas que no se solapen entre sí y que maximice 
la ganancia total obtenida.

REGLAS DE RESOLUCIÓN:
1. Ordenamiento: Para aplicar PD, primero se deben ordenar las charlas según 
   su horario de finalización.
2. Pre-procesamiento: Para cada charla 'i', es útil conocer cuál es la última 
   charla 'j' (donde j < i) que es compatible (su fin es menor o igual al 
   inicio de i).
3. Ecuación de Recurrencia:
   OPT(i) = max( OPT(i-1), valor_i + OPT(p(i)) )
   Donde p(i) es la charla compatible anterior más cercana.
4. Reconstrucción: Una vez calculada la ganancia máxima en la tabla de óptimos, 
   se debe realizar un camino inverso para identificar qué charlas fueron 
   elegidas (aquellas que hicieron que el valor del óptimo cambiara).

COMPLEJIDAD:
- Temporal: El ordenamiento es O(n log n). El cálculo de p(i) puede ser O(n^2) 
  o O(n log n) con búsqueda binaria. El llenado de la tabla es O(n).
- Espacial: O(n) para almacenar la tabla de óptimos y las conexiones.
================================================================================
"""

def maximizar_ganancia_charlas(charlas):
    """
    Implementa Weighted Interval Scheduling mediante Programación Dinámica.

    Parámetros:
    -----------
    charlas : list[tuple]
        Lista de triplas (inicio, fin, valor).

    Retorna:
    --------
    list[tuple]
        Lista de las charlas seleccionadas para maximizar la ganancia.
    """
    if not charlas:
        return []

    # TIP: Primero ordená las charlas por horario de finalización. 
    # Luego, construí una estructura que para cada charla te diga 
    # cuál es la anterior compatible más cercana.

    pass

def calcular_optimos(charlas, p):
    """
    Genera la tabla de resultados óptimos utilizando la ecuación de recurrencia.
    """
    
    # TIP: Recordá que para cada charla tenés dos opciones: 
    # o la tomás (sumando su valor al óptimo de la anterior compatible) 
    # o no la tomás (manteniendo el óptimo acumulado hasta la charla anterior).
    
    pass

def reconstruir_charlas(charlas, optimos, p):
    """
    Identifica las charlas incluidas comparando los valores de la tabla OPT.
    """
    
    # TIP: Empezá desde el final. Si OPT[i] == OPT[i-1], la charla i no fue 
    # incluida. De lo contrario, sumala a la solución y saltá a la charla 
    # indicada por p[i].
    
    pass

# charlas = [
#     (4, 8, 5), 
#     (14, 16, 2), 
#     (16, 17, 4),
#     (2, 8, 4),
#     (9, 11, 4),
#     (11, 12, 1)
# ]
# print(scheduling(charlas))