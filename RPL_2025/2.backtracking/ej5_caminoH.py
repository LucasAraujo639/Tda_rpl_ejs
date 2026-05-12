"""
================================================================================
CONSIGNA: CAMINO HAMILTONIANO (BACKTRACKING)
================================================================================
Un camino hamiltoniano es un camino en un grafo (dirigido o no dirigido) que 
visita cada uno de los vértices exactamente una vez. 

A diferencia de los caminos de Euler (que recorren todas las aristas), encontrar 
un camino hamiltoniano es un problema NP-completo. Por ello, utilizaremos 
Backtracking para explorar las rutas posibles.

LÓGICA DEL ALGORITMO:
1. Selección de Inicio: Dado que un camino hamiltoniano puede empezar en 
   cualquier vértice, el algoritmo debe intentar iniciar el recorrido desde 
   cada vértice del grafo.
2. Exploración (DFS con Backtracking): Desde el vértice actual, nos movemos a 
   un vecino que aún no haya sido visitado.
3. Caso Base (Éxito): Si la cantidad de vértices en el camino actual es igual 
   a la cantidad total de vértices en el grafo, hemos encontrado un camino 
   hamiltoniano.
4. Retroceso (Backtrack): Si desde el vértice actual no podemos alcanzar una 
   solución (porque no hay vecinos sin visitar y el camino no está completo), 
   debemos desmarcar el vértice como visitado, quitarlo del camino y 
   retroceder para probar una ruta diferente.

REQUERIMIENTO:
Implementar la función `camino_hamiltoniano` que devuelva una lista con el 
orden de los vértices que forman el camino, o una lista vacía/None si no 
existe tal camino.
================================================================================
"""

def camino_hamiltoniano(grafo):
    """
    Función principal que intenta hallar un camino hamiltoniano.

    Parámetros:
    -----------
    grafo : Objeto Grafo
        El grafo sobre el cual buscar el camino.

    Retorna:
    --------
    list
        Una lista de vértices en orden de visita, o una lista vacía si no hay.
    """
    # TIP: Iterá sobre cada vértice del grafo y usalo como punto de partida 
    # para la función de backtracking. Si alguna llamada tiene éxito, 
    # retorná ese camino inmediatamente.
    
    pass

def caminoH_bt(grafo, v_actual, visitados, camino_parcial):
    """
    Algoritmo recursivo para construir el camino hamiltoniano.

    Parámetros:
    -----------
    grafo : Objeto Grafo
    v_actual : Vértice
        El vértice donde nos encontramos actualmente.
    visitados : set
        Conjunto de vértices ya incluidos en el camino.
    camino_parcial : list
        Lista con el orden de los vértices visitados hasta el momento.

    Retorna:
    --------
    list
        El camino completo si se encontró, o una versión que indique falla.
    """
    
    # TIP: Al entrar, marcá 'v_actual' como visitado y agregalo al camino.
    # Si el tamaño del camino es igual al total de vértices, ¡terminaste!
    # Si no, recorré los adyacentes de 'v_actual'. No olvides "limpiar" 
    # (hacer el pop y el remove) si la rama de exploración falla.
    
    pass