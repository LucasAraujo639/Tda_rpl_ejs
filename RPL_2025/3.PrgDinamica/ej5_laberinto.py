"""
Dado un laberinto representado por una grilla, queremos calcular la ganancia máxima que existe desde la posición (0,0) hasta la posición NxM. Los movimientos permitidos son, desde la esquina superior izquierda (el (0,0)), nos podemos mover hacia abajo o hacia la derecha. Pasar por un casillero determinado (i, j) nos da una ganancia de V_{i,j}. Implementar un algoritmo que, por programación dinámica, obtenga la máxima ganancia a través del laberinto. Hacer una reconstrucción del camino que se debe transitar. Indicar y justificar la complejidad del algoritmo implementado. Si hay algunos lugares por los que no podemos pasar (obstáculos), ¿cómo se debe modificar para resolver el mismo problema?

Aclaración: solamente por simplicidad de las pruebas automáticas, devolver en este caso la ganancia máxima obtenible. Tener en cuenta que en un examen se pediría la reconstrucción de cómo se obtiene la ganancia.
"""

#ec de recurrencia, debo ver si conviene ir hacia abajo o hacia la derecha. para el casillero (i,j) me quedare del mejor camino,
# que puede ser venir de (i-i,j) o de (i, j-1)
def buscarOptimos(matriz):
   
    return optimos

def reconstruccion(matriz, optimos, i, j):
   
    
    return sol

def laberinto(matriz):
    
    
    return optimos[len(optimos), len(optimos[0])]


matriz = [
 [5, 8, 0, 1],
 [2, 6, 9, 4],
 [7, 0, 2, 3]
]
print(laberinto(matriz))