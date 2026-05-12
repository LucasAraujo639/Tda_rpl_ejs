"""
================================================================================
CONSIGNA: SUBARREGLO DE SUMA MÁXIMA (MAXIMUM SUBARRAY PROBLEM - DYC)
================================================================================
Dado un arreglo de n enteros que puede contener números tanto positivos como 
negativos, el objetivo es encontrar el subarreglo contiguo cuya suma sea la 
mayor posible.

LÓGICA DE DIVISIÓN Y CONQUISTA:
Para resolver este problema en $O(n \log n)$, dividimos el arreglo a la mitad. 
La suma máxima puede encontrarse en tres lugares posibles:
1.  **Lado Izquierdo**: El subarreglo máximo está contenido totalmente en la 
    mitad izquierda.
2.  **Lado Derecho**: El subarreglo máximo está contenido totalmente en la 
    mitad derecha.
3.  **Cruzado**: El subarreglo máximo comienza en la mitad izquierda y termina 
    en la mitad derecha, pasando obligatoriamente por el medio.

ESTRATEGIA PARA EL CASO CRUZADO:
Para el caso cruzado, no podemos usar recursión simple. Debemos:
- Partir desde el medio hacia la izquierda, acumulando la suma y guardando la 
  máxima encontrada.
- Partir desde el medio hacia la derecha, acumulando la suma y guardando la 
  máxima encontrada.
- La suma máxima cruzada será la combinación de ambas partes.

JUSTIFICACIÓN DE COMPLEJIDAD:
- **A = 2**: Realizamos dos llamadas recursivas (mitad izquierda y derecha).
- **B = 2**: El tamaño del problema se divide por la mitad en cada paso.
- **C = 1**: El cálculo de la suma cruzada requiere recorrer el subarreglo una 
  vez, lo que es lineal.
Según el Teorema Maestro, al ser $\log_2(2) = 1$, la complejidad es **O(n log n)**.
================================================================================
"""

def max_subarray(arr):
    """
    Función principal que utiliza división y conquista para hallar el subarreglo.

    Parámetros:
    -----------
    arr : list[int]
        Arreglo de números enteros.

    Retorna:
    --------
    list[int]
        El subarreglo contiguo que maximiza la suma.
    """
    
    # TIP: El caso base es cuando el arreglo tiene un solo elemento.
    # En el paso recursivo, calculá el máximo izquierdo, el máximo derecho
    # y llamá a una función auxiliar para obtener el máximo cruzado.
    
    pass

def max_cruzado(arr, medio):
    """
    Encuentra el subarreglo de suma máxima que atraviesa el punto medio.

    Retorna:
    --------
    list[int]
        El subarreglo que cruza el medio con la mayor suma posible.
    """
    
    # TIP: Iterá desde 'medio' hacia 0 para encontrar la mejor parte izquierda.
    # Luego, iterá desde 'medio + 1' hasta el final para la mejor parte derecha.
    # Uní ambos resultados.
    
    pass

# Complejidad: O(n log n)
# Justificación: T(n) = 2T(n/2) + O(n) -> Teorema Maestro Caso 2.