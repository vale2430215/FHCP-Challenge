"""ABC discreto: obreras, observadoras y exploradoras; conserva el mejor global."""
import random
from control import Seguimiento, PresupuestoAgotado, entero


def colonia_abejas(grafo, n_fuentes=30, limite=100, max_ciclos=1_000_000,
                   tiempo_max=60, semilla=None, max_evaluaciones=None):
    entero("n_fuentes", n_fuentes)
    entero("limite", limite, 0)
    entero("max_ciclos", max_ciclos)
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    def aleatoria():
        return rng.sample(range(grafo.n), grafo.n)
    def vecino(r):
        r = r[:]
        i, j = sorted(rng.sample(range(grafo.n), 2))
        if rng.random() < 0.5:
            r[i:j + 1] = reversed(r[i:j + 1])
        else:
            r[i], r[j] = r[j], r[i]
        return r
    fuentes, costos = [], []
    pruebas = [0] * n_fuentes
    try:
        for _ in range(n_fuentes):
            s.comprobar()
            r = aleatoria()
            c = s.evaluar(r)
            fuentes.append(r)
            costos.append(c)
        def intentar(k, ciclo):
            s.comprobar()
            cand = vecino(fuentes[k])
            c = s.evaluar(cand, ciclo)
            if c <= costos[k]:
                pruebas[k] = 0 if c < costos[k] else pruebas[k] + 1
                fuentes[k], costos[k] = cand, c
            else:
                pruebas[k] += 1
        for ciclo in range(1, max_ciclos + 1):
            for k in range(n_fuentes):
                intentar(k, ciclo)
            calidad = [1 / (1 + c) for c in costos]
            for k in rng.choices(range(n_fuentes), weights=calidad, k=n_fuentes):
                intentar(k, ciclo)
            for k in range(n_fuentes):
                if pruebas[k] > limite:
                    s.comprobar()
                    r = aleatoria()
                    # Evaluar también actualiza el archivo del mejor global.
                    c = s.evaluar(r, ciclo)
                    fuentes[k], costos[k], pruebas[k] = r, c, 0
    except PresupuestoAgotado:
        pass
    return s.resultado()
