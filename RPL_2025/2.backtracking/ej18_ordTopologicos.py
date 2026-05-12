"""
================================================================================
CONSIGNA: CONTEO DE TODOS LOS ORDENAMIENTOS TOPOLÓGICOS (BACKTRACKING)
================================================================================
Un ordenamiento topológico de un grafo dirigido acíclico (DAG) es una secuencia 
lineal de todos sus vértices tal que, para cada arista dirigida (u, v), el 
vértice 'u' aparece antes que 'v' en el ordenamiento.

Mientras que un algoritmo estándar (como el de Kahn o DFS) encuentra un único 
ordenamiento topológico, en este ejercicio debemos encontrar la CANTIDAD TOTAL 
de ordenamientos posibles.

LÓGICA DE BACKTRACKING:
1. Candidatos: En cada paso, los candidatos a ser agregados a nuestro orden 
   parcial son todos aquellos vértices que:
   - Aún no han sido visitados/incluidos.
   - Tienen grado de entrada 0 (o bien, todos sus predecesores ya están en el 
     conjunto parcial).
2. Exploración: Para cada candidato válido, lo agregamos al camino parcial, 
   reducimos virtualmente el grado de entrada de sus vecinos y llamamos a la 
   recursión para elegir el siguiente vértice.
3. Retroceso (Backtrack): Una vez explorada la rama, debemos quitar el vértice 
   del camino y restaurar los grados de entrada para probar otras combinaciones.
4. Caso Base: Si el tamaño del camino parcial es igual al número total de 
   vértices del grafo, hemos hallado un ordenamiento válido completo.

REQUERIMIENTO:
La función `contar_ordenamientos` debe retornar un número entero que represente 
el total de secuencias topológicas distintas que admite el grafo.
================================================================================
"""

def contar_ordenamientos(grafo):
    """
    Calcula la cantidad total de posibles ordenamientos topológicos de un DAG.

    Parámetros:
    -----------
    grafo : Objeto Grafo (dirigido y acíclico)

    Retorna:
    --------
    int
        La cantidad de órdenes topológicos distintos.
    """
    vertices = grafo.obtener_vertices()
    grados_entrada = {v: 0 for v in vertices}
    
    # TIP: Primero calculá el grado de entrada real de cada vértice. 
    # Un vértice solo puede ser el siguiente en el ordenamiento si su 
    # grado de entrada actual es 0.
    
    pass

def contar_ordenamientos_bt(grafo, grados_entrada, visitados, parcial):
    """
    Función recursiva que explora todas las permutaciones válidas.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    grados_entrada : dict
        Diccionario con el grado de entrada actual de cada vértice.
    visitados : set
        Vértices que ya forman parte del orden actual.
    parcial : list
        Lista que construye el ordenamiento actual.

    Retorna:
    --------
    int: Suma de ordenamientos encontrados desde este estado.
    """
    
    # TIP: Iterá por TODOS los vértices. Si un vértice no fue visitado 
    # y tiene grado_entrada[v] == 0:
    # 1. Marcalo como visitado.
    # 2. Restale 1 al grado de entrada de todos sus adyacentes.
    # 3. Llamá recursivamente y sumá el resultado.
    # 4. RESTAURÁ los valores (backtrack) para la siguiente iteración del for.
    
    pass