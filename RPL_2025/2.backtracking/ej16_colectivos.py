"""
================================================================================
CONSIGNA: EL PROBLEMA DE LOS COLECTIVOS (K-COLORING MÍNIMO)
================================================================================
El gobierno de Agrabah necesita repintar sus líneas de colectivos. La restricción 
es que si dos líneas comparten una misma parada, deben tener colores distintos 
para no confundir a los pasajeros. El objetivo es hallar el valor mínimo 'k' 
(número cromático) de colores necesarios para cumplir esta regla.

MODELADO DEL PROBLEMA:
Para resolver esto mediante grafos, debemos realizar las siguientes analogías:
1. Vértices: Cada línea de colectivo es un nodo en el grafo.
2. Aristas: Existe una conexión entre dos nodos si ambas líneas de colectivo 
   coinciden en al menos una parada común.
3. Coloreo: Asignar un color a cada nodo de forma que nodos adyacentes tengan 
   colores diferentes.

EVALUACIÓN DEL MÍNIMO K:
Dado que encontrar el número cromático exacto es un problema de optimización 
complejo, utilizaremos Backtracking para probar diferentes configuraciones. 
Podemos ir incrementando K hasta encontrar la primera solución válida, o bien 
explorar las asignaciones buscando minimizar el valor máximo de color utilizado.

COMPLEJIDAD:
El algoritmo de coloreo tiene una complejidad de O(k^V), donde V es la cantidad 
de líneas de colectivo y k la cantidad de colores. Al ser un problema 
NP-completo, el uso de podas es fundamental para reducir el espacio de búsqueda.
================================================================================
"""

def pintar_colectivos(colectivos, paradas):
    """
    Determina el mínimo k de colores para las líneas de colectivo.

    Parámetros:
    -----------
    colectivos : list
        Lista con los nombres o IDs de las líneas de colectivos.
    paradas : list[list]
        Lista de paradas, donde cada parada contiene las líneas que pasan por ella.

    Retorna:
    --------
    int
        El valor mínimo k de colores necesarios.
    """
    
    # 1. Modelar: Crear el grafo donde los colectivos son vértices y hay 
    # aristas entre los que comparten parada.
    
    # 2. Backtracking: Buscar la asignación de colores que minimice el k.
    
    # TIP: Podés intentar resolver el problema de "colorear con k" para 
    # k = 1, 2, 3... hasta que la función de backtracking devuelva True.
    
    pass

def modelar_grafo(colectivos, paradas):
    """
    Construye el grafo de interferencias entre líneas de colectivos.
    """
    
    # TIP: Por cada parada en la lista de paradas, realizá un producto 
    # cartesiano (doble for) entre los colectivos presentes para 
    # agregar las aristas correspondientes.
    
    pass

def es_compatible(grafo, v_actual, colores_asignados, color_a_probar):
    """
    Verifica si el color asignado a v_actual no colisiona con sus vecinos.
    """
    
    # TIP: Recorré los adyacentes de v_actual en el grafo y fijate 
    # si alguno ya tiene asignado el 'color_a_probar'.
    
    pass

def backtrack_coloreo(grafo, vertices, indice, colores_asignados, k):
    """
    Intenta colorear el grafo usando exactamente k colores.
    """
    
    # TIP: Es similar al ejercicio de N-Coloring. Si lográs completar 
    # todos los vértices con k colores, significa que ese k es posible.
    
    pass