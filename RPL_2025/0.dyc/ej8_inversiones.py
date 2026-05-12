"""
================================================================================
CONSIGNA: CONTEO DE INVERSIONES (DIVISIÓN Y CONQUISTA)
================================================================================
Dada una lista de elementos desordenada (B), se define una "inversión" como un 
par de índices (i, j) tales que i < j pero B[i] > B[j]. El objetivo es contar 
la cantidad total de inversiones necesarias para que el arreglo B quede 
completamente ordenado, utilizando la técnica de División y Conquista.

LÓGICA DE DIVISIÓN Y CONQUISTA:
El algoritmo se basa en una modificación del ordenamiento por mezcla (Merge Sort):
1. División: Dividir el arreglo B en dos mitades (izquierda y derecha).
2. Conquista: Contar recursivamente las inversiones en cada mitad.
3. Combinación (Merge): Al fusionar las dos mitades ordenadas, si un elemento 
   de la derecha es menor que uno de la izquierda, se han detectado 
   inversiones. Específicamente, si B_der[j] < B_izq[i], entonces B_der[j] es 
   menor que todos los elementos restantes en B_izq (desde el índice i hasta 
   el final), ya que B_izq ya está ordenado.

JUSTIFICACIÓN DE COMPLEJIDAD:
Para el Teorema Maestro, la relación de recurrencia es:
$T(n) = aT(n/b) + f(n)$
Donde:
- $a = 2$: Número de llamados recursivos.
- $b = 2$: Factor de división del problema.
- $f(n) = n^1$: Tiempo lineal para la etapa de combinación (merge).

Dado que $\log_b(a) = \log_2(2) = 1$, y esto es igual al exponente de $n$, el 
algoritmo cae en el segundo caso del Teorema Maestro, resultando en una 
complejidad de **O(n log n)**.
================================================================================
"""

def contar_inversiones(A, B):
    """
    Función principal que inicia el conteo de inversiones.

    Parámetros:
    -----------
    A : list
        Arreglo ordenado (referencia de orden).
    B : list
        Arreglo desordenado sobre el cual contar inversiones.

    Retorna:
    --------
    int
        La cantidad total de inversiones en B.
    """
    # TIP: Aunque recibís el arreglo A, el conteo de inversiones clásico se 
    # basa en comparar los elementos dentro de B durante el proceso de merge.
    
    pass

def conteo_recursivo(arreglo):
    """
    Divide el arreglo y combina los resultados contando inversiones.

    Retorna:
    --------
    tuple (lista_ordenada, total_inversiones)
    """
    
    # TIP: El caso base es un arreglo de longitud 1 (0 inversiones).
    # En la etapa de combinación, cuando elijas un elemento de la derecha 
    # antes que uno de la izquierda, sumá a las inversiones la cantidad 
    # de elementos que quedaban en la lista izquierda.

    pass

# Justificación Teorema Maestro:
# A = 
# B = 
# C = 
# Complejidad Final: