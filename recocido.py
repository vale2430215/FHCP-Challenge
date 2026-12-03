"""Recocido simulado: swaps obligatorios y opción de vecindario mixto 2-opt."""
import math
import random
from aptitud import delta_swap, delta_inversion
from control import Seguimiento, PresupuestoAgotado, entero, real


def recocido_simulado(grafo, T0=2.0, alfa=0.999995, T_min=0.01,
                      max_iter=10_000_000, tiempo_max=60, semilla=None,
                      max_evaluaciones=None, vecindario="mixto"):
    real("T0", T0, abierto=True)
    real("alfa", alfa, abierto=True, maximo=1)
    real("T_min", T_min, abierto=True, maximo=T0)
    entero("max_iter", max_iter)
    if vecindario not in ("swap", "mixto"):
        raise ValueError("vecindario debe ser swap o mixto")
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    ruta = list(range(grafo.n))
    rng.shuffle(ruta)
    c = s.evaluar(ruta)
    T = T0
    try:
        for it in range(1, max_iter + 1):
            s.comprobar()
            i, j = sorted(rng.sample(range(grafo.n), 2))
            invertir = vecindario == "mixto" and rng.random() < 0.5
            nuevo = s.evaluar_delta(ruta, c, i, j, it,
                                    delta_inversion if invertir else delta_swap)
            d = nuevo - c
            if d <= 0 or rng.random() < math.exp(-d / T):
                if invertir:
                    ruta[i:j + 1] = reversed(ruta[i:j + 1])
                else:
                    ruta[i], ruta[j] = ruta[j], ruta[i]
                c = nuevo
                s.registrar(ruta, c)
            T = max(T * alfa, T_min)
    except PresupuestoAgotado:
        pass
    return s.resultado()
