"""GA de control: selección por torneo, OX circular, swaps y elitismo."""
import random
from control import Seguimiento, PresupuestoAgotado, entero, real


def cruza_ox(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.sample(range(n), 2))
    b += 1
    hijo = [None] * n
    hijo[a:b] = p1[a:b]
    usados = set(p1[a:b])
    orden = p2[b:] + p2[:b]
    posiciones = list(range(b, n)) + list(range(a))
    for i, v in zip(posiciones, (v for v in orden if v not in usados)):
        hijo[i] = v
    return hijo


def algoritmo_genetico(grafo, tam_pob=100, generaciones=1_000_000, p_cruza=0.9,
                       p_mut=0.2, elite=2, torneo=3, tiempo_max=60, semilla=None,
                       max_evaluaciones=None):
    entero("tam_pob", tam_pob, 3)
    entero("generaciones", generaciones)
    entero("elite", elite)
    entero("torneo", torneo)
    if elite >= tam_pob or torneo > tam_pob:
        raise ValueError("Se requiere elite < tam_pob y torneo <= tam_pob")
    real("p_cruza", p_cruza, maximo=1)
    real("p_mut", p_mut, maximo=1)
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    pob, costos = [], []
    try:
        for _ in range(tam_pob):
            s.comprobar()
            r = rng.sample(range(grafo.n), grafo.n)
            c = s.evaluar(r)
            pob.append(r)
            costos.append(c)
        def elegir():
            candidatos = rng.sample(range(tam_pob), torneo)
            return pob[min(candidatos, key=costos.__getitem__)]
        for gen in range(1, generaciones + 1):
            s.comprobar()
            orden = sorted(range(tam_pob), key=costos.__getitem__)
            nueva = [pob[k][:] for k in orden[:elite]]
            nuevos_costos = [costos[k] for k in orden[:elite]]
            while len(nueva) < tam_pob:
                s.comprobar()
                p1, p2 = elegir(), elegir()
                hijo = cruza_ox(p1, p2, rng) if rng.random() < p_cruza else p1[:]
                if rng.random() < p_mut:
                    i, j = rng.sample(range(grafo.n), 2)
                    hijo[i], hijo[j] = hijo[j], hijo[i]
                c = s.evaluar(hijo, gen)
                nueva.append(hijo)
                nuevos_costos.append(c)
            pob, costos = nueva, nuevos_costos
    except PresupuestoAgotado:
        pass
    return s.resultado()
