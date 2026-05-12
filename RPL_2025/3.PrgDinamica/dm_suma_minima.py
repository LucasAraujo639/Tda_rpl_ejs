"""
================================================================================
CONSIGNA: DOMINATING SET DE SUMA MÍNIMA EN UN GRAFO "CAMINO" (PD)
================================================================================
Dado un grafo dirigido con estructura de camino (v1 -> v2 -> ... -> vn), donde 
cada vértice tiene un peso asociado (positivo), debemos encontrar un subconjunto 
de vértices D tal que cada vértice del grafo esté "dominado":
- O bien el vértice i está en D.
- O bien el vecino anterior (i-1) está en D.
- O bien el vecino siguiente (i+1) está en D.

El objetivo es MINIMIZAR la suma de los pesos de los vértices elegidos.

ECUACIÓN DE RECURRENCIA:
Para un vértice i, debemos considerar qué decisiones tomar para asegurar que 
él y sus vecinos queden cubiertos, basándonos en los resultados óptimos de 
los subproblemas anteriores (0..i-1).

Preguntas teóricas a resolver:
1. Definir la ecuación de recurrencia detalladamente.
2. Justificar la complejidad temporal (debería ser lineal O(n)).
3. Justificar la complejidad espacial y explicar cómo optimizarla (¿es 
   necesario guardar todo el arreglo de óptimos para calcular el valor final?).
4. Realizar la reconstrucción de la solución para devolver los vértices.

REQUERIMIENTO:
La función debe devolver la lista de vértices que conforman el conjunto 
dominante de suma mínima.
================================================================================
"""

def dominating_set_camino(grafo):
    """
    Calcula el Dominating Set de suma mínima para un grafo camino.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        Grafo con estructura de camino y pesos en sus vértices.

    Retorna:
    --------
    list
        Lista de los vértices que minimizan la suma de dominación.
    """
    vertices = grafo.obtener_vertices()
    n = len(vertices)
    if n == 0: return []

    # TIP: Definí un arreglo de 'optimos' donde cada posición i guarde 
    # el costo mínimo para cubrir hasta el vértice i. 
    # Analizá los casos base: ¿Cuánto cuesta cubrir un grafo de 1, 2 o 3 nodos?
    
    pass

def buscar_optimos(pesos):
    """
    Completa la tabla de programación dinámica.
    """
    
    # TIP: Para calcular OPT[i], pensá en las opciones:
    # 1. Incluís el vértice i (y te apoyás en el óptimo de i-1 o i-2).
    # 2. No incluís el i, por lo que el i-1 DEBE estar incluido para dominar a i.
    
    pass

def reconstruir_solucion(pesos, optimos):
    """
    Recorre la tabla de óptimos hacia atrás para identificar qué 
    vértices fueron seleccionados.
    """
    
    # TIP: Compará el valor de optimos[i] con las posibles decisiones 
    # que lo generaron para decidir si el vértice i pertenece al conjunto.
    
    pass

# Complejidad Temporal:
# Complejidad Espacial:
# Optimización de espacio: