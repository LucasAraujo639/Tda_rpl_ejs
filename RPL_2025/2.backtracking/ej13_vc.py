"""
================================================================================
CONSIGNA: VERTEX COVER MÍNIMO (BACKTRACKING)
================================================================================
Un "Vertex Cover" (recubrimiento de vértices) es un subconjunto de vértices de un 
grafo G tal que TODAS las aristas del grafo tienen, al menos, uno de sus 
extremos dentro de ese subconjunto. 

En términos prácticos, si seleccionamos los vértices del Vertex Cover, hemos 
"cubierto" o "vigilado" todas las conexiones del grafo. El objetivo de este 
ejercicio es encontrar el Vertex Cover MÍNIMO, es decir, aquel que utiliza la 
menor cantidad posible de vértices para cumplir la condición.

LÓGICA DE BACKTRACKING:
1. Decisión: Para cada vértice del grafo, tenemos la opción de incluirlo en el 
   Vertex Cover o no.
2. Validación de Solución: Un conjunto parcial es una solución válida si no 
   existe ninguna arista en el grafo cuyos dos extremos estén fuera del conjunto.
3. Poda (Pruning): 
   - Si el tamaño del conjunto parcial actual ya es igual o mayor al tamaño de 
     la mejor solución encontrada hasta ahora, no tiene sentido seguir 
     agregando vértices por esa rama.
4. Caso Base: Cuando terminamos de procesar todos los vértices, verificamos si 
   el conjunto actual cubre todas las aristas y si es más pequeño que el 
   récord anterior.

REQUERIMIENTO:
La función `vertex_cover_min` debe retornar una lista con los identificadores 
de los vértices que forman el recubrimiento mínimo.
================================================================================
"""

def vertex_cover_min(grafo):
    """
    Encuentra el conjunto mínimo de vértices que cubren todas las aristas.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        Grafo no dirigido a procesar.

    Retorna:
    --------
    list
        Lista de vértices que conforman el Vertex Cover mínimo.
    """
    vertices = grafo.obtener_vertices()
    mejor_solucion = None  # Puede inicializarse con la lista de todos los vértices
    
    # TIP: Definí una función auxiliar para el backtracking. Recordá que 
    # una solución inicial válida siempre es el conjunto de todos los vértices.
    
    pass

def es_recubrimiento_valido(grafo, conjunto_parcial):
    """
    Verifica si el conjunto dado cubre todas las aristas del grafo.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    conjunto_parcial : list o set
        Vértices seleccionados.

    Retorna:
    --------
    bool: True si todas las aristas tienen al menos un extremo en el conjunto.
    """
    
    # TIP: Iterá sobre todas las aristas del grafo. Si encontrás una arista 
    # (u, v) tal que ni 'u' ni 'v' están en conjunto_parcial, entonces False.
    
    pass

def vc_bt(grafo, vertices, indice, parcial, mejor_solucion):
    """
    Algoritmo recursivo para buscar el recubrimiento de menor tamaño.
    """
    
    # TIP: Al igual que en Independent Set, aquí buscás minimizar. 
    # Si len(parcial) >= len(mejor_solucion), podés podar esa rama.
    # No olvides verificar la validez del recubrimiento al final de la recursión
    # o como condición de éxito.

    pass