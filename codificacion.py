"""Codificacion por claves aleatorias (random keys / SPV) para DE y PSO.

DE y PSO trabajan con vectores de numeros reales, pero una solucion del problema
es una PERMUTACION de vertices. Para conectar ambos mundos:

    claves = [0.71, 0.05, 0.93, 0.30]   (un numero real por vertice)
    ruta   = vertices ordenados por su clave de menor a mayor = [1, 3, 0, 2]

Regla "menor valor de posicion" (SPV, Smallest Position Value). Sea cual sea el
vector real, la decodificacion SIEMPRE da una permutacion valida, asi que nunca
aparecen rutas ilegales y DE/PSO pueden operar en el espacio continuo sin cambios.
"""


def decodificar(claves):
    return sorted(range(len(claves)), key=claves.__getitem__)
