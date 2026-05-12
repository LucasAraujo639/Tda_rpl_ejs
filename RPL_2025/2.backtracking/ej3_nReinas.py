"""
================================================================================
CONSIGNA: EL PROBLEMA DE LAS N-REINAS (BACKTRACKING)
================================================================================
El desafío clásico de las N-Reinas consiste en ubicar 'n' reinas en un tablero de 
ajedrez de n x n de modo que ninguna reina pueda atacar a otra. 

REGLAS DE ATAQUE EN EL AJEDREZ:
Una reina puede atacar a cualquier otra pieza que se encuentre en su misma:
1. Fila.
2. Columna.
3. Diagonal (tanto principal como secundaria).

LÓGICA DE RESOLUCIÓN (BACKTRACKING):
El algoritmo debe intentar colocar una reina por vez. Si la posición elegida 
es "segura" (no hay conflictos con reinas colocadas anteriormente), se procede 
a intentar colocar la siguiente reina. 

PUNTO CLAVE DE PODA:
Si en algún momento no es posible colocar una reina en una fila/columna 
determinada sin entrar en conflicto, el algoritmo debe retroceder (backtrack) 
y cambiar la posición de la reina colocada en el paso anterior.

OBJETIVO:
Implementar la función `nreinas` que reciba el tamaño del tablero `n` y 
devuelva una lista de coordenadas (fila, columna) con las posiciones de las 
n reinas, o `None` si no existe una solución para ese tamaño.
================================================================================
"""

def nreinas(n):
    """
    Función principal que busca ubicar n reinas sin conflictos.

    Parámetros:
    -----------
    n : int
        El tamaño del tablero (n x n) y la cantidad de reinas a colocar.

    Retorna:
    --------
    list[tuple] o None
        Una lista de tuplas (f, c) con las posiciones finales, o None.
    """
    
    # TIP: Podés representar el tablero como un grafo donde las aristas 
    # conectan posiciones que se atacan entre sí, o usar una matriz/listas
    # para controlar las filas, columnas y diagonales ocupadas.
    
    pass

def es_seguro(posicion_actual, reinas_colocadas, grafo_o_reglas):
    """
    Verifica si colocar una reina en la posición actual genera conflictos.

    Parámetros:
    -----------
    posicion_actual : tuple
        La coordenada (f, c) donde se quiere colocar la reina.
    reinas_colocadas : list
        Lista de coordenadas de las reinas ya ubicadas en el tablero.

    Retorna:
    --------
    bool: True si la posición es segura, False si hay conflicto.
    """
    
    # TIP: Si usás el enfoque de grafo, verificá si la posicion_actual 
    # tiene aristas con alguna de las reinas_colocadas. 
    # Si no usás grafos, chequeá: f1 == f2, c1 == c2 o |f1-f2| == |c1-c2|.
    
    pass

def nreinas_bt(n, indice_vertice, parcial, vertices, grafo):
    """
    Función recursiva para explorar la ubicación de las reinas.
    """
    
    # TIP: Para optimizar, en lugar de probar todos los vértices, 
    # recordá que cada reina DEBE ir en una fila distinta. 
    # Si len(parcial) == n, encontraste la solución.
    
    pass