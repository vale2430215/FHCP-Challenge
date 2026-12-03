"""ACO MAX-MIN sobre aristas existentes, con heurística de grado residual."""
import random
from control import Seguimiento, PresupuestoAgotado, entero, real


def colonia_hormigas(grafo, n_hormigas=20, alfa=1.0, beta=3.0, rho=0.1,
                     tau_min=0.01, tau_max=1.0, paciencia=150,
                     max_ciclos=1_000_000, tiempo_max=60, semilla=None,
                     max_evaluaciones=None):
    for nombre, valor in (("n_hormigas", n_hormigas), ("paciencia", paciencia),
                          ("max_ciclos", max_ciclos)):
        entero(nombre, valor)
    real("alfa", alfa)
    real("beta", beta)
    real("rho", rho, abierto=True, maximo=1)
    real("tau_min", tau_min, abierto=True)
    real("tau_max", tau_max, minimo=tau_min)
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    n = grafo.n
    ady = [sorted(a) for a in grafo.ady]  # orden estable entre ejecuciones
    tau = [{v: tau_max for v in vecinos} for vecinos in ady]
    def construir():
        inicial = rng.randrange(n)
        visitado = [False] * n
        libres = list(map(len, ady))
        pendientes, pos = list(range(n)), list(range(n))
        def visitar(u):
            visitado[u] = True
            for w in ady[u]:
                libres[w] -= 1
            k, ultimo = pos[u], pendientes[-1]
            pendientes[k], pos[ultimo] = ultimo, k
            pendientes.pop()
        ruta, actual = [inicial], inicial
        visitar(inicial)
        for _ in range(n - 1):
            cand = [v for v in ady[actual] if not visitado[v]]
            if cand:
                pesos = [(tau[actual][v] ** alfa) / ((1 + libres[v]) ** beta)
                         for v in cand]
                elegido = rng.choices(cand, weights=pesos)[0]
            else:
                elegido = pendientes[rng.randrange(len(pendientes))]
            ruta.append(elegido)
            visitar(elegido)
            actual = elegido
        return ruta
    def depositar(ruta, c):
        for i, u in enumerate(ruta):
            v = ruta[(i + 1) % n]
            if v in tau[u]:
                valor = min(tau_max, tau[u][v] + 1 / (1 + c))
                tau[u][v] = tau[v][u] = valor
    sin_mejora = 0
    try:
        for ciclo in range(1, max_ciclos + 1):
            anterior = s.c_mejor
            mejor_ciclo, c_ciclo = None, n + 1
            for _ in range(n_hormigas):
                s.comprobar()
                ruta = construir()
                c = s.evaluar(ruta, ciclo)
                if c < c_ciclo:
                    mejor_ciclo, c_ciclo = ruta, c
            sin_mejora = 0 if s.c_mejor < anterior else sin_mejora + 1
            for tu in tau:
                for v in tu:
                    tu[v] = max(tau_min, tu[v] * (1 - rho))
            depositar(mejor_ciclo, c_ciclo)
            depositar(s.mejor, s.c_mejor)
            if sin_mejora >= paciencia:
                for tu in tau:
                    for v in tu:
                        tu[v] = tau_max
                sin_mejora = 0
    except PresupuestoAgotado:
        pass
    return s.resultado()
