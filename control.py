"""Validación, presupuesto e historial común para las seis metaheurísticas."""
import math
from time import perf_counter
from aptitud import costo, es_permutacion


class PresupuestoAgotado(Exception):
    pass


def entero(nombre, valor, minimo=1):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{nombre} debe ser entero >= {minimo}")


def real(nombre, valor, minimo=0, maximo=None, abierto=False):
    if (not isinstance(valor, (int, float)) or isinstance(valor, bool)
            or not math.isfinite(valor) or (valor <= minimo if abierto else valor < minimo)
            or (maximo is not None and valor > maximo)):
        raise ValueError(f"{nombre}: valor fuera del intervalo permitido")


class Seguimiento:
    def __init__(self, grafo, tiempo_max, max_evaluaciones=None):
        real("tiempo_max", tiempo_max, abierto=True)
        if max_evaluaciones is not None:
            entero("max_evaluaciones", max_evaluaciones)
        self.grafo, self.limite, self.max_eval = grafo, tiempo_max, max_evaluaciones
        self.inicio = perf_counter()  # incluye inicialización de poblaciones
        self.evaluaciones = self.iteracion = 0
        self.mejor = None
        self.c_mejor = grafo.n + 1
        self.historial = []
        self.razon = "iteraciones"

    def comprobar(self):
        if self.mejor is not None:
            if self.c_mejor == 0:
                self.razon = "solucion"
            elif self.max_eval is not None and self.evaluaciones >= self.max_eval:
                self.razon = "evaluaciones"
            elif perf_counter() - self.inicio >= self.limite:
                self.razon = "tiempo"
            else:
                return
            raise PresupuestoAgotado

    def evaluar(self, ruta, iteracion=0):
        self.comprobar()
        c = costo(self.grafo, ruta)
        self.evaluaciones += 1
        self.iteracion = iteracion
        self.registrar(ruta, c)
        return c

    def evaluar_delta(self, ruta, c, i, j, iteracion, delta):
        self.comprobar()
        valor = c + delta(self.grafo, ruta, i, j)
        self.evaluaciones += 1
        self.iteracion = iteracion
        return valor

    def punto(self):
        return {"iteracion": self.iteracion, "evaluaciones": self.evaluaciones,
                "tiempo_s": perf_counter() - self.inicio, "costo": self.c_mejor}

    def registrar(self, ruta, c):
        if c < self.c_mejor:
            self.mejor, self.c_mejor = ruta[:], c
            self.historial.append(self.punto())

    def resultado(self):
        # Detecta la razón de parada aunque el último paso agotara un for natural.
        try:
            self.comprobar()
        except PresupuestoAgotado:
            pass
        tiempo = perf_counter() - self.inicio
        assert es_permutacion(self.grafo, self.mejor), "Ruta interna inválida"
        assert costo(self.grafo, self.mejor) == self.c_mejor, "Costo interno inconsistente"
        final = self.punto()
        final["tiempo_s"] = tiempo
        self.historial.append(final)
        return {"ruta": self.mejor, "costo": self.c_mejor, "iteraciones": self.iteracion,
                "evaluaciones": self.evaluaciones, "tiempo": tiempo,
                "motivo_parada": self.razon, "historial": self.historial}
