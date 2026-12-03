"""Grafos simples no dirigidos y lectura estricta del formato HCP/EDGE_LIST."""
from pathlib import Path
import random


class Grafo:
    def __init__(self, n, aristas, nombre="grafo"):
        if type(n) is not int or n < 3:
            raise ValueError("Un grafo debe tener al menos 3 vértices")
        self.n, self.nombre = n, str(nombre)
        self.ady = [set() for _ in range(n)]
        for u, v in aristas:
            if type(u) is not int or type(v) is not int or not (0 <= u < n and 0 <= v < n):
                raise ValueError(f"Arista fuera de rango: {(u, v)}")
            if u == v:
                raise ValueError("No se admiten lazos en un grafo simple")
            self.ady[u].add(v)
            self.ady[v].add(u)
        self.num_aristas = sum(map(len, self.ady)) // 2

    def hay_arista(self, u, v):
        return v in self.ady[u]

    def __repr__(self):
        return f"Grafo({self.nombre}: n={self.n}, m={self.num_aristas})"


def cargar_hcp(ruta):
    ruta = Path(ruta)
    cabecera, aristas = {}, []
    en_aristas = terminado = False
    with ruta.open(encoding="utf-8-sig") as archivo:
        for numero, linea in enumerate(archivo, 1):
            linea = linea.strip()
            if not linea:
                continue
            if en_aristas:
                if linea.upper() in ("-1", "EOF"):
                    terminado = True
                    break
                partes = linea.split()
                if len(partes) != 2:
                    raise ValueError(f"{ruta}:{numero}: se esperaba una arista u v")
                try:
                    aristas.append(tuple(int(v) - 1 for v in partes))
                except ValueError as exc:
                    raise ValueError(f"{ruta}:{numero}: vértice no entero") from exc
            elif linea.upper() == "EDGE_DATA_SECTION":
                en_aristas = True
            elif ":" in linea:
                clave, valor = linea.split(":", 1)
                cabecera[clave.strip().upper()] = valor.strip()
            else:
                raise ValueError(f"{ruta}:{numero}: cabecera no reconocida")
    if not en_aristas or not terminado:
        raise ValueError(f"{ruta}: faltan EDGE_DATA_SECTION o terminador -1/EOF")
    if cabecera.get("TYPE", "").upper() != "HCP":
        raise ValueError(f"{ruta}: TYPE debe ser HCP")
    if cabecera.get("EDGE_DATA_FORMAT", "").upper() != "EDGE_LIST":
        raise ValueError(f"{ruta}: sólo se admite EDGE_LIST")
    try:
        n = int(cabecera["DIMENSION"])
    except (KeyError, ValueError) as exc:
        raise ValueError(f"{ruta}: DIMENSION ausente o inválida") from exc
    return Grafo(n, aristas, cabecera.get("NAME", ruta.name))


def generar_grafo_sintetico(n, extra=2, semilla=0):
    if type(n) is not int or n < 3 or type(extra) is not int or extra < 0:
        raise ValueError("Se requiere n >= 3 y extra >= 0, ambos enteros")
    rng = random.Random(semilla)
    ciclo = list(range(n))
    rng.shuffle(ciclo)
    aristas = [(ciclo[i], ciclo[(i + 1) % n]) for i in range(n)]
    for _ in range(extra * n):
        u, v = rng.sample(range(n), 2)
        aristas.append((u, v))
    return Grafo(n, aristas, f"sintetico_{n}"), ciclo


def guardar_tour(grafo, ruta, destino):
    """Exporta exclusivamente ciclos verificados, con vértices 1..n (FHCP)."""
    from aptitud import es_ciclo_hamiltoniano
    if not es_ciclo_hamiltoniano(grafo, ruta):
        raise ValueError("La ruta no constituye un ciclo hamiltoniano")
    texto = [f"NAME : {grafo.nombre}", "COMMENT : Ciclo verificado por este proyecto",
             "TYPE : TOUR", f"DIMENSION : {grafo.n}", "TOUR_SECTION"]
    texto += [str(v + 1) for v in ruta] + ["-1", "EOF"]
    Path(destino).write_text("\n".join(texto) + "\n", encoding="utf-8")
