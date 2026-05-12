"""
================================================================================
CONSIGNA: CONJUNTO INDEPENDIENTE MÁXIMO (MAXIMUM INDEPENDENT SET - BT)
================================================================================
El objetivo de este ejercicio es hallar el Conjunto Independiente de mayor 
tamaño posible en un grafo no dirigido genérico. 

A diferencia del ejercicio anterior donde buscábamos un tamaño 'n' específico, 
aquí no conocemos el tamaño del conjunto de antemano. Debemos explorar todas 
las combinaciones posibles para encontrar aquella que contenga la mayor 
cantidad de vértices.

REGLAS DE BACKTRACKING Y OPTIMIZACIÓN:
1. Decisión: Para cada vértice del grafo, tenemos dos caminos: incluirlo en el 
   conjunto (si no es adyacente a los ya elegidos) o descartarlo.
2. Actualización del Máximo: Cada vez que logramos un conjunto parcial más 
   grande que el mejor encontrado hasta ahora, actualizamos nuestra solución.
3. Poda por Cota Superior: Si el tamaño del conjunto parcial actual sumado a 
   la cantidad de vértices que todavía quedan por procesar es menor o igual 
   al tamaño de la mejor solución ya encontrada, no tiene sentido seguir 
   explorando esa rama (nunca superaremos el récord actual).

REQUERIMIENTO:
La función `independent_set` debe retornar una lista con los vértices que 
conforman el conjunto independiente de cardinalidad máxima.
================================================================================
"""

def independent_set(grafo):
    """
    Función principal para encontrar el Independent Set Máximo.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        Grafo no dirigido sobre el cual buscar.

    Retorna:
    --------
    list
        Lista de vértices que forman el conjunto independiente más grande.
    """
    vertices = grafo.obtener_vertices()
    
    # TIP: Inicializá las estructuras para el camino parcial y la mejor 
    # solución encontrada. Luego dispará la recursión.
    
    pass

def es_valido(grafo, parcial, v_actual):
    """
    Chequea si el vértice actual puede unirse al conjunto sin romper 
    la independencia.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    parcial : list
        Vértices seleccionados actualmente.
    v_actual : Vértice
        El candidato a ser agregado.

    Retorna:
    --------
    bool: True si no tiene aristas con nadie en 'parcial'.
    """
    
    # TIP: Basta con verificar si el v_actual está unido a 
    # cualquiera de los vértices que ya están en el conjunto parcial.
    
    pass

def is_maximo_bt(grafo, vertices, indice, parcial, mejor_solucion):
    """
    Algoritmo de backtracking para maximizar el tamaño del conjunto.
    """
    
    # TIP: Primero, si el parcial actual es más grande que mejor_solucion, 
    # actualizala. Segundo, aplicá la poda: si len(parcial) + restantes 
    # no supera a len(mejor_solucion), cortá la ejecución de esa rama.

    pass