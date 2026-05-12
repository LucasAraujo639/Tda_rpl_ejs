"""
================================================================================
CONSIGNA: EL PROBLEMA DE LOS GUARDIAS EN EL TABLERO
================================================================================
El objetivo es ubicar la mayor cantidad posible de guardias en un tablero de 
dimensiones N x M (representado por una matriz de casilleros). 

REGLAS DE VIGILANCIA:
1. Cada guardia se coloca en una celda específica (i, j).
2. Un guardia vigila su propia celda y TODAS las celdas adyacentes (incluyendo 
   diagonales). Esto implica un área de 3x3 centrada en el guardia.
3. RESTRICCIÓN CRÍTICA: Ninguna celda puede ser vigilada por más de un guardia. 
   Es decir, las áreas de vigilancia de los guardias no pueden solaparse en 
   absoluto. Si una celda (x, y) ya está bajo la vigilancia de un guardia "A", 
   no se puede colocar un guardia "B" cuya área de efecto alcance esa misma celda.

ESTRATEGIA RECOMENDADA (Greedy):
Se debe recorrer el tablero celda por celda (por filas y columnas). Si una celda 
no se encuentra bajo la vigilancia de ningún guardia colocado previamente, se 
debe posicionar un guardia allí y marcar inmediatamente todas las celdas que 
pasa a vigilar como "ocupadas" o "bajo vigilancia".

Este enfoque busca minimizar el espacio desperdiciado colocando guardias lo más 
cerca posible entre sí sin romper la regla de no solapamiento.
================================================================================
"""

def ubicar_guardias(tablero):
    """
    Determina la posición óptima de los guardias utilizando una estrategia greedy.

    Parámetros:
    -----------
    tablero : list[list]
        Una matriz (lista de listas) que representa el terreno de N x M.

    Retorna:
    --------
    list[tuple]
        Una lista de tuplas (f, c) con las coordenadas donde se colocaron guardias.
    """
    
    # TIP: Podés usar un conjunto (set) para guardar las coordenadas (i, j) 
    # que ya están siendo vigiladas y así consultar rápidamente si una 
    # celda está libre antes de colocar un guardia.
    
    pass

def marcar_area_vigilancia(posicion, vigiladas, filas, columnas):
    """
    Calcula y agrega todas las celdas adyacentes (incluyendo diagonales) 
    de un guardia a la estructura de celdas ocupadas.

    Parámetros:
    -----------
    posicion : tuple
        Tupla (i, j) con la ubicación del guardia recién colocado.
    vigiladas : set
        Conjunto de celdas que ya están bajo vigilancia.
    filas : int
        Cantidad total de filas del tablero.
    columnas : int
        Cantidad total de columnas del tablero.

    Retorna:
    --------
    set
        El conjunto actualizado con las nuevas celdas marcadas.
    """
    
    # TIP: Recordá verificar los límites del tablero (0 <= i < filas) 
    # para no intentar marcar celdas fuera de la matriz.
    
    pass