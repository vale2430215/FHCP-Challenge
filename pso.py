"""PSO gbest con claves aleatorias; el mejor global es memoria, no un agente líder."""
import random
from codificacion import decodificar
from control import Seguimiento, PresupuestoAgotado, entero, real


def pso(grafo, tam_enjambre=40, w=0.7, c1=1.5, c2=1.5, vmax=0.5,
        max_iter=1_000_000, tiempo_max=60, semilla=None, max_evaluaciones=None):
    entero("tam_enjambre", tam_enjambre)
    entero("max_iter", max_iter)
    real("w", w, maximo=1)
    real("c1", c1)
    real("c2", c2)
    real("vmax", vmax, abierto=True)
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    n = grafo.n
    x, v, pbest, c_pbest = [], [], [], []
    gbest, c_global = None, n + 1
    try:
        for _ in range(tam_enjambre):
            s.comprobar()
            xi = [rng.random() for _ in range(n)]
            vi = [rng.uniform(-0.1, 0.1) for _ in range(n)]
            c = s.evaluar(decodificar(xi))
            x.append(xi)
            v.append(vi)
            pbest.append(xi[:])
            c_pbest.append(c)
            if c < c_global:
                gbest, c_global = xi[:], c
        for it in range(1, max_iter + 1):
            # Actualización síncrona del referente social para esta iteración.
            social = gbest[:]
            for i in range(tam_enjambre):
                s.comprobar()
                xi, vi, pb = x[i], v[i], pbest[i]
                for d in range(n):
                    vel = (w * vi[d] + c1 * rng.random() * (pb[d] - xi[d])
                           + c2 * rng.random() * (social[d] - xi[d]))
                    vi[d] = max(-vmax, min(vmax, vel))
                    xi[d] += vi[d]
                c = s.evaluar(decodificar(xi), it)
                if c <= c_pbest[i]:
                    pbest[i], c_pbest[i] = xi[:], c
                    if c < c_global:
                        gbest, c_global = xi[:], c
    except PresupuestoAgotado:
        pass
    return s.resultado()
