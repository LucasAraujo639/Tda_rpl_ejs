"""
================================================================================
CONSIGNA: COLOREO DE GRAFOS (N-COLORING) MEDIANTE BACKTRACKING
================================================================================
El problema del coloreo de grafos consiste en asignar un color a cada vértice del 
grafo de tal manera que no existan dos vértices adyacentes (conectados por una 
arista) que compartan el mismo color.

En este ejercicio, se debe determinar si es posible realizar dicho coloreo 
utilizando, como máximo, 'n' colores distintos.

LÓGICA DE BACKTRACKING:
1. Selección de Candidatos: Para el vértice actual, se deben probar todos los 
   colores disponibles (del 0 al n-1).
2. Validación (Poda): Antes de pasar al siguiente vértice, se debe verificar 
   si el color asignado al vértice actual es válido. Un color es válido si 
   ninguno de los vecinos ya coloreados tiene ese mismo color.
3. Exploración: Si el color es válido, se procede a intentar colorear el 
   siguiente vértice de la lista.
4. Retroceso (Backtrack): Si tras probar todos los colores en un vértice no 
   se encuentra una solución, se debe deshacer la asignación actual y retornar 
   falso para que el nivel anterior de la recursión pruebe con una opción distinta.

REQUERIMIENTO:
La función principal debe retornar un booleano (True/False) indicando si el 
coloreo es posible o no.
================================================================================
"""

def colorear(grafo, n):
    """
    Función principal que inicia el proceso de coloreo.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        El grafo a colorear.
    n : int
        La cantidad máxima de colores permitidos.

    Retorna:
    --------
    bool
        True si es posible pintar el grafo con n colores, False en caso contrario.
    """
    vertices = grafo.obtener_vertices()
    colores_asignados = {} # Diccionario para guardar {vértice: color}
    
    # TIP: Prepará la llamada a la función recursiva pasando los vértices 
    # y el índice inicial (0).
    
    pass

def es_compatible(grafo, v_actual, colores_asignados):
    """
    Verifica si el color asignado al vértice actual no entra en conflicto 
    con sus vecinos.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    v_actual : Identificador del vértice
    colores_asignados : dict
        Estado actual de la asignación de colores.

    Retorna:
    --------
    bool: True si no hay conflictos de color, False si un vecino tiene el mismo color.
    """
    
    # TIP: Iterá sobre los adyacentes de v_actual y chequeá si alguno 
    # ya está en el diccionario 'colores_asignados' con el mismo color.
    
    pass

def colorear_bt(grafo, vertices, n, indice, colores_asignados):
    """
    Algoritmo de backtracking para intentar asignar colores recursivamente.
    """
    
    # TIP: Si el índice llegó al final de la lista de vértices, ¡éxito! 
    # Si no, probá en un ciclo cada color i en range(n), asignalo 
    # y llamá recursivamente si es compatible. No olvides borrar 
    # la asignación si la rama no prospera.

    pass

# h = g.Grafo()
# h.agregar_arista("0","1",1)
# h.agregar_arista("0","4",1)
# h.agregar_arista("0","5",1)
# h.agregar_arista("1","2",1)
# h.agregar_arista("1","5",1)
# h.agregar_arista("2","3",1)
# h.agregar_arista("3","4",1)
# h.agregar_arista("4","5",1)
# h.agregar_arista("4","6",1)
# h.agregar_arista("5","6",1)
# print(colorear(h,3))