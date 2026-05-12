"""
================================================================================
CONSIGNA: CONJUNTO INDEPENDIENTE MÁXIMO EN UN ÁRBOL
================================================================================
El objetivo de este ejercicio es encontrar el Conjunto Independiente Máximo (MIS) 
dentro de una estructura de Árbol. 

DEFINICIONES:
1. Conjunto Independiente: Es un subconjunto de vértices tal que ningún par de 
   vértices en el conjunto es adyacente (no están conectados directamente).
2. Conjunto Máximo: Es el conjunto independiente que contiene la mayor cantidad 
   posible de vértices.

REGLA ESTRATÉGICA (Greedy):
Para maximizar el conjunto en un árbol, una estrategia efectiva es observar las 
hojas (nodos con un solo vecino). 
- Si incluimos una hoja en nuestro conjunto, "bloqueamos" únicamente a su padre.
- Si incluyéramos al padre, podríamos estar bloqueando a múltiples hojas (hijos).

Por lo tanto, la lógica greedy dicta: 
Mientras el árbol no esté vacío, buscamos las hojas actuales, las agregamos al 
conjunto independiente, y eliminamos tanto a la hoja como a su padre del árbol 
(ya que el padre ya no puede ser elegido). Se repite el proceso con el árbol 
resultante hasta que no queden vértices.

¿POR QUÉ ES ÓPTIMO?
Al elegir las hojas, garantizamos que estamos tomando la decisión menos 
costosa en términos de "opciones futuras eliminadas", permitiéndonos 
seleccionar la mayor cantidad de nodos posible hacia la raíz.
================================================================================
"""

def obtener_conjunto_independiente_maximo(grafo_arbol):
    """
    Implementa el algoritmo Greedy para hallar el conjunto independiente máximo.

    Parámetros:
    -----------
    grafo_arbol : Grafo (Objeto con métodos obtener_vertices, adyacentes, borrar_vertice)
        La estructura del árbol a procesar.

    Retorna:
    --------
    list
        Una lista con los identificadores de los vértices que forman el 
        conjunto independiente máximo.
    """
    
    # TIP: Podés iterar en un bucle 'while' mientras existan vértices en el árbol.
    # En cada paso, identificá quiénes son hojas hoy, guardalas y eliminá a sus 
    # vecinos directos para que no sean procesados.
    
    pass