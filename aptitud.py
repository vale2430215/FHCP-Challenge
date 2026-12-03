"""Costo: conexiones inexistentes, incluido el cierre. Cero equivale a éxito."""


def es_permutacion(grafo, ruta):
    return (isinstance(ruta, (list, tuple)) and len(ruta) == grafo.n
            and all(type(v) is int and 0 <= v < grafo.n for v in ruta)
            and len(set(ruta)) == grafo.n)


def costo(grafo, ruta):
    """O(n). Uso interno: la ruta debe ser una permutación válida."""
    return sum(ruta[(i + 1) % len(ruta)] not in grafo.ady[u]
               for i, u in enumerate(ruta))


def es_ciclo_hamiltoniano(grafo, ruta):
    return es_permutacion(grafo, ruta) and costo(grafo, ruta) == 0


def delta_swap(grafo, ruta, i, j):
    """Diferencia exacta en O(1), sin modificar permanentemente la ruta."""
    n = len(ruta)
    posiciones = {(i - 1) % n, i, (j - 1) % n, j}
    def malas():
        return sum(ruta[(p + 1) % n] not in grafo.ady[ruta[p]] for p in posiciones)
    antes = malas()
    ruta[i], ruta[j] = ruta[j], ruta[i]
    despues = malas()
    ruta[i], ruta[j] = ruta[j], ruta[i]
    return despues - antes


def delta_inversion(grafo, ruta, i, j):
    """Diferencia O(1) de invertir [i,j], válida para grafos no dirigidos."""
    n = len(ruta)
    if i == j or (i == 0 and j == n - 1):
        return 0
    a, b, c, d = ruta[(i - 1) % n], ruta[i], ruta[j], ruta[(j + 1) % n]
    return (int(c not in grafo.ady[a]) + int(d not in grafo.ady[b])
            - int(b not in grafo.ady[a]) - int(d not in grafo.ady[c]))
