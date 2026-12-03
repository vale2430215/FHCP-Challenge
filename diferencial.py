"""DE/rand/1/bin generacional con claves aleatorias y límites [0,1]."""
import random
from codificacion import decodificar
from control import Seguimiento, PresupuestoAgotado, entero, real


def evolucion_diferencial(grafo, tam_pob=60, F=0.5, CR=0.9,
                          generaciones=1_000_000, tiempo_max=60, semilla=None,
                          max_evaluaciones=None):
    entero("tam_pob", tam_pob, 4)
    entero("generaciones", generaciones)
    real("F", F, abierto=True, maximo=2)
    real("CR", CR, maximo=1)
    s = Seguimiento(grafo, tiempo_max, max_evaluaciones)
    rng = random.Random(semilla)
    n = grafo.n
    pob, costos = [], []
    try:
        for _ in range(tam_pob):
            s.comprobar()
            x = [rng.random() for _ in range(n)]
            c = s.evaluar(decodificar(x))
            pob.append(x)
            costos.append(c)
        for gen in range(1, generaciones + 1):
            # Todos los donantes proceden de la generación anterior.
            nueva, nuevos_costos = [], []
            for i in range(tam_pob):
                s.comprobar()
                a, b, c = rng.sample([k for k in range(tam_pob) if k != i], 3)
                xa, xb, xc, xi = pob[a], pob[b], pob[c], pob[i]
                jrand = rng.randrange(n)
                prueba = [min(1.0, max(0.0, xa[d] + F * (xb[d] - xc[d])))
                          if rng.random() < CR or d == jrand else xi[d]
                          for d in range(n)]
                ct = s.evaluar(decodificar(prueba), gen)
                nueva.append(prueba if ct <= costos[i] else xi)
                nuevos_costos.append(min(ct, costos[i]))
            pob, costos = nueva, nuevos_costos
    except PresupuestoAgotado:
        pass
    return s.resultado()
