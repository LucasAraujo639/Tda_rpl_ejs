"""
================================================================================
CONSIGNA: CONJUNTO DOMINANTE MÍNIMO (DOMINATING SET - BACKTRACKING)
================================================================================
Se define un "Dominating Set" (Conjunto Dominante) de un grafo G como un 
subconjunto de vértices D tal que cada vértice del grafo cumple con al menos 
una de estas dos condiciones:
1. El vértice ya pertenece al conjunto D.
2. El vértice tiene, al menos, un vecino que pertenece al conjunto D.

Es decir, el conjunto D "domina" a todos los vértices del grafo, ya sea por 
presencia física o por adyacencia directa. El objetivo es encontrar el 
conjunto dominante que utilice la MÍNIMA cantidad de vértices.

LÓGICA DE BACKTRACKING:
1. Exploración: Para cada vértice, evaluamos si incluirlo o no en el conjunto 
   dominante potencial.
2. Poda por Tamaño: Si el tamaño del conjunto parcial que estamos armando ya es 
   igual o mayor al tamaño del mejor conjunto dominante encontrado hasta ahora, 
   no tiene sentido seguir explorando esa rama.
3. Validación: Al finalizar el recorrido de los vértices (o antes, si queremos 
   optimizar), verificamos si el conjunto acumulado realmente domina a todos 
   los vértices del grafo original.
4. Caso Base: Cuando se han procesado todos los vértices, si el conjunto es 
   válido y es más chico que el actual "mejor", se guarda como la nueva solución.

REQUERIMIENTO:
La función `dominating_set_min` debe retornar una lista con los vértices del 
conjunto dominante de menor tamaño posible.
================================================================================
"""

def dominating_set_min(grafo):
    """
    Calcula el conjunto dominante mínimo mediante backtracking.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        Grafo sobre el cual hallar el conjunto dominante.

    Retorna:
    --------
    list
        Lista de vértices que conforman el conjunto dominante mínimo.
    """
    vertices = grafo.obtener_vertices()
    
    # TIP: Podés inicializar la mejor solución con la lista de todos los 
    # vértices (que por definición es un Dominating Set) para tener una 
    # cota inicial de comparación.
    
    pass

def es_dominante(grafo, conjunto_parcial):
    """
    Verifica si para todo vértice v de G, v está en el conjunto o tiene 
    un vecino en el conjunto.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    conjunto_parcial : list o set
        Subconjunto de vértices a evaluar.

    Retorna:
    --------
    bool: True si el conjunto es dominante, False en caso contrario.
    """
    
    # TIP: Recorré todos los vértices del grafo. Para cada uno que NO esté 
    # en 'conjunto_parcial', verificá si alguno de sus adyacentes sí lo está.
    
    pass

def ds_bt(grafo, vertices, indice, parcial, mejor_solucion):
    """
    Algoritmo recursivo para buscar el conjunto dominante más pequeño.
    """
    
    # TIP: Utilizá un índice para avanzar sobre la lista de vértices. 
    # Recordá las dos llamadas recursivas: una incluyendo a vertices[indice] 
    # y otra excluyéndolo, siempre podando si len(parcial) >= len(mejor_solucion).

    pass