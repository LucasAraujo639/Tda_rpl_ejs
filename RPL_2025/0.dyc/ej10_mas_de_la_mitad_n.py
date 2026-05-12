"""
================================================================================
CONSIGNA: ELEMENTO MAYORITARIO EN TIEMPO LINEAL O(n)
================================================================================
El objetivo es encontrar si existe un elemento que aparece más de n/2 veces en 
un arreglo de tamaño n. 

RESTRICCIÓN DE COMPLEJIDAD:
A diferencia del enfoque estándar de división y conquista de O(n log n), este 
algoritmo debe ejecutarse en O(n). Para lograrlo mediante División y Conquista, 
utilizamos una técnica de "reducción de candidatos".

LÓGICA DEL ALGORITMO:
1. Agrupamiento: Se procesa el arreglo en pares. 
   - Si los dos elementos de un par son iguales, ese elemento es un candidato 
     potencial y se "promociona" al siguiente nivel (se agrega a una nueva lista).
   - Si son distintos, no se promociona ninguno (se descartan ambos).
2. Recursión: Se aplica el mismo proceso sobre la lista de elementos 
   promocionados (que ahora tiene un tamaño máximo de n/2).
3. Caso Especial (Impar): Si la lista tiene un número impar de elementos, el 
   último queda "huérfano" y debe ser tratado con cuidado o evaluado al final.
4. Verificación: El algoritmo recursivo devuelve un único "candidato". Al final, 
   se debe realizar una pasada lineal O(n) sobre el arreglo original para 
   contar las apariciones reales y confirmar si efectivamente supera n/2.

JUSTIFICACIÓN POR TEOREMA MAESTRO:
$T(n) = 1T(n/2) + O(n)$
- A = 1 (Solo una llamada recursiva con los elementos promocionados).
- B = 2 (El tamaño del problema se reduce a la mitad).
- C = 1 (El procesamiento de pares y la verificación final son lineales).
Como $\log_2(1) = 0$ y $0 < 1$, por Teorema Maestro la complejidad es **O(n)**.
================================================================================
"""

def mas_de_la_mitad(arr):
    """
    Función principal que busca el elemento mayoritario.

    Parámetros:
    -----------
    arr : list
        Arreglo de elementos.

    Retorna:
    --------
    Elemento o None
        El elemento mayoritario si existe, de lo contrario None.
    """
    if not arr:
        return None
    
    # 1. Obtener el candidato mediante la reducción recursiva.
    # 2. Contar las apariciones del candidato en el arreglo original.
    
    pass

def obtener_candidato_dyc(arr):
    """
    Reduce el arreglo buscando un candidato que pueda ser el mayoritario.
    """
    
    # TIP: Procesá el arreglo de a pares: arr[i] y arr[i+1]. 
    # Si son iguales, guardá uno en una lista de 'promocionados'.
    # Si la longitud es impar, el último elemento podría ser importante.
    # Llamá recursivamente con la lista de promocionados.
    
    pass