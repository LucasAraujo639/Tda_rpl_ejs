"""
================================================================================
CONSIGNA: CONJUNTO INDEPENDIENTE DE TAMAÑO N (BACKTRACKING)
================================================================================
El problema consiste en determinar si existe un subconjunto de exactamente 'n' 
vértices en un grafo no dirigido tal que no haya aristas entre ninguno de ellos. 
A este subconjunto se lo conoce como "Conjunto Independiente".

A diferencia del ejercicio anterior (que era sobre árboles), en un grafo 
genérico este problema es NP-completo, por lo cual utilizaremos una estrategia 
de Backtracking para explorar las combinaciones de vértices.

REGLAS DEL ALGORITMO:
1. Exploración: En cada paso, debemos decidir si incluir el vértice actual en 
   nuestro subconjunto parcial o no.
2. Poda (Pruning): Es fundamental optimizar la búsqueda. No debemos seguir 
   explorando si:
   - El conjunto parcial actual ya viola la condición (hay dos vértices unidos).
   - Ya no quedan suficientes vértices en el grafo para llegar a completar 'n'.
3. Caso Base: Si el tamaño del conjunto parcial es igual a 'n' y se cumple la 
   condición de independencia, hemos encontrado una solución.

OBJETIVO:
Implementar la función `no_adyacentes` que devuelva la lista de vértices si se 
encuentra una solución, o `None` en caso contrario.
================================================================================
"""

def no_adyacentes(grafo, n):
    """
    Función principal que prepara los datos y lanza el backtracking.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        Grafo no dirigido sobre el cual buscar el conjunto.
    n : int
        Cantidad de vértices requerida para el conjunto independiente.

    Retorna:
    --------
    list o None
        Una lista con los n vértices que cumplen la condición, o None si no existe.
    """
    vertices = grafo.obtener_vertices()
    
    # TIP: Llamá a una función auxiliar recursiva (wrapper) pasando el índice 
    # del vértice actual, el conjunto parcial que estás armando y los límites.
    
    pass

def es_independiente(grafo, conjunto_parcial):
    """
    Verifica si dentro del conjunto de vértices dado existe alguna adyacencia.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    conjunto_parcial : list
        Vértices seleccionados hasta el momento.

    Retorna:
    --------
    bool: True si es un conjunto independiente, False de lo contrario.
    """
    
    # TIP: Podés optimizar esto verificando solo el último vértice agregado 
    # contra los anteriores para evitar chequeos redundantes.
    
    pass

def backtracking_is(grafo, vertices, n, indice, parcial):
    """
    Función recursiva para explorar las combinaciones de vértices.
    """
    
    # TIP: No olvides los casos base: 
    # 1. ¿Logramos len(parcial) == n? 
    # 2. ¿Nos quedamos sin vértices para elegir?
    # Luego, realizá las dos llamadas recursivas: una incluyendo a 
    # vertices[indice] y otra salteándolo.
    
    pass