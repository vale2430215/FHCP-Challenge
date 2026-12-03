"""Regresiones de invariantes, presupuestos, operadores y entrega CLI."""
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from aptitud import costo, delta_swap, delta_inversion, es_ciclo_hamiltoniano, es_permutacion
from codificacion import decodificar
from ejecutar import FUNCIONES
from genetico import cruza_ox
from grafo import Grafo, cargar_hcp, generar_grafo_sintetico, guardar_tour
from verificar import leer_tour

BASE = Path(__file__).resolve().parents[1]
HCP = """NAME : prueba
TYPE : HCP
DIMENSION : 4
EDGE_DATA_FORMAT : EDGE_LIST
EDGE_DATA_SECTION
1 2
2 3
3 4
4 1
-1
EOF
"""


class ProyectoTests(unittest.TestCase):
    def setUp(self):
        self.g = Grafo(4, [(0, 1), (1, 2), (2, 3), (3, 0)])

    def test_verificacion_rechaza_rutas_malformadas(self):
        self.assertTrue(es_ciclo_hamiltoniano(self.g, [0, 1, 2, 3]))
        for ruta in ([], [0, 1, 2], [0, 1, 1, 3], [0, 1, 2, 4], [-1, 0, 1, 2],
                     [False, 1, 2, 3], [0., 1, 2, 3], None, "0123"):
            with self.subTest(ruta=ruta):
                self.assertFalse(es_ciclo_hamiltoniano(self.g, ruta))
        self.assertEqual(costo(self.g, [0, 2, 1, 3]), 2)
        # Tres pasos válidos no bastan: hay que comprobar el cierre.
        camino = Grafo(4, [(0, 1), (1, 2), (2, 3)])
        self.assertEqual(costo(camino, [0, 1, 2, 3]), 1)

    def test_deltas_coinciden_con_recalculo(self):
        rng = random.Random(37)
        for n in range(3, 18):
            g, _ = generar_grafo_sintetico(n, extra=1, semilla=32)
            for _ in range(60):
                ruta = rng.sample(range(n), n)
                i, j = sorted(rng.sample(range(n), 2))
                for delta, inversion in ((delta_swap, False), (delta_inversion, True)):
                    original = ruta[:]
                    diferencia = delta(g, ruta, i, j)
                    self.assertEqual(ruta, original)
                    otra = ruta[:]
                    if inversion:
                        otra[i:j+1] = reversed(otra[i:j+1])
                    else:
                        otra[i], otra[j] = otra[j], otra[i]
                    self.assertEqual(diferencia, costo(g, otra) - costo(g, ruta))

    def test_ox_y_claves_conservan_permutaciones(self):
        rng = random.Random(12)
        for n in range(3, 35):
            for _ in range(15):
                hijo = cruza_ox(rng.sample(range(n), n), rng.sample(range(n), n), rng)
                self.assertEqual(sorted(hijo), list(range(n)))
            self.assertEqual(sorted(decodificar([0.5] * n)), list(range(n)))
        self.assertEqual(decodificar([.71, .05, .93, .30]), [1, 3, 0, 2])

    def test_hcp_estricto_y_tour(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "g.hcp"
            p.write_text(HCP)
            g = cargar_hcp(p)
            self.assertEqual((g.n, g.num_aristas), (4, 4))
            salida = Path(d) / "g.tour"
            guardar_tour(g, [0, 1, 2, 3], salida)
            self.assertEqual(leer_tour(salida), [0, 1, 2, 3])
            with self.assertRaises(ValueError):
                guardar_tour(g, [0, 2, 1, 3], salida)
            for texto in (HCP.replace("DIMENSION : 4", ""), HCP.replace("1 2", "1 5"),
                          HCP.replace("1 2", "0 2"), HCP.replace("1 2", "1 1"),
                          HCP.replace("EDGE_LIST", "ADJ_LIST"), HCP.replace("-1\nEOF", "")):
                p.write_text(texto)
                with self.assertRaises(ValueError):
                    cargar_hcp(p)

    def test_seis_algoritmos_invariantes_y_reproducibilidad(self):
        g, _ = generar_grafo_sintetico(16, extra=0, semilla=938)
        for nombre, fn in FUNCIONES.items():
            with self.subTest(algoritmo=nombre):
                r = fn(g, semilla=4, tiempo_max=10, max_evaluaciones=250)
                otro = fn(g, semilla=4, tiempo_max=10, max_evaluaciones=250)
                self.assertTrue(es_permutacion(g, r["ruta"]))
                self.assertEqual(costo(g, r["ruta"]), r["costo"])
                self.assertEqual(r["ruta"], otro["ruta"])
                self.assertLessEqual(r["evaluaciones"], 250)
                cs = [p["costo"] for p in r["historial"]]
                self.assertEqual(cs, sorted(cs, reverse=True))
                for campo in ("tiempo_s", "evaluaciones", "iteracion"):
                    xs = [p[campo] for p in r["historial"]]
                    self.assertEqual(xs, sorted(xs))
                self.assertEqual(r["historial"][-1]["costo"], r["costo"])
                uno = fn(g, semilla=4, tiempo_max=10, max_evaluaciones=1)
                self.assertEqual(uno["evaluaciones"], 1)
                self.assertEqual(uno["motivo_parada"], "solucion" if uno["costo"] == 0 else "evaluaciones")

    def test_abejas_conserva_mejor_exploradora(self):
        from control import Seguimiento
        original = Seguimiento.evaluar
        vistos = []
        def registrar(s, ruta, iteracion=0):
            c = original(s, ruta, iteracion)
            vistos.append(c)
            return c
        from abejas import colonia_abejas
        g, _ = generar_grafo_sintetico(8, extra=0, semilla=938)
        with patch.object(Seguimiento, "evaluar", registrar):
            r = colonia_abejas(g, n_fuentes=1, limite=0, max_ciclos=1, semilla=11)
        self.assertEqual(r["costo"], min(vistos))
        self.assertEqual(len(vistos), 4)
        self.assertLess(vistos[-1], min(vistos[:-1]))

    def test_parametros_invalidos(self):
        for nombre, fn in FUNCIONES.items():
            for kwargs in ({"tiempo_max": 0}, {"tiempo_max": float("nan")}, {"max_evaluaciones": 0}):
                with self.subTest(algoritmo=nombre, kwargs=kwargs), self.assertRaises(ValueError):
                    fn(self.g, **kwargs)
        for alg, kwargs in (("SA", {"max_iter": 0}), ("SA", {"T_min": 0}),
                            ("GA", {"generaciones": 0}), ("GA", {"tam_pob": 2}),
                            ("ACO", {"max_ciclos": 0}), ("ACO", {"rho": 0}),
                            ("BEE", {"n_fuentes": 0}), ("DE", {"tam_pob": 3}),
                            ("PSO", {"vmax": -1})):
            with self.subTest(algoritmo=alg, kwargs=kwargs), self.assertRaises(ValueError):
                FUNCIONES[alg](self.g, **kwargs)

    def test_presupuesto_tiempo_interrumpe(self):
        from time import perf_counter
        g, _ = generar_grafo_sintetico(20, extra=0, semilla=53)
        for alg, fn in FUNCIONES.items():
            inicio = perf_counter()
            r = fn(g, tiempo_max=0.005, semilla=2)
            self.assertLess(perf_counter() - inicio, 1.0)
            self.assertIn(r["motivo_parada"], ("tiempo", "solucion"))

    def test_cli_exportacion_y_verificacion(self):
        with tempfile.TemporaryDirectory() as d:
            salida = Path(d) / "demo.csv"
            cmd = [sys.executable, str(BASE / "ejecutar.py"), "--demo", "--n", "6", "--extra", "3",
                   "--corridas", "1", "--tiempo", "0.05", "--salida", str(salida)]
            proceso = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(proceso.returncode, 0, proceso.stderr)
            datos = json.loads(salida.with_name("demo_detalle.json").read_text())
            self.assertTrue(datos["completo"])
            self.assertEqual(len(datos["corridas"]), 6)
            self.assertIn("control.py", datos["fuentes_sha256"])
            for r in datos["corridas"]:
                self.assertEqual(r["ruta_base1"], [v+1 for v in r["ruta_base0"]])
                if r["exito"]:
                    self.assertTrue((salida.parent / r["tour"]).exists())
            repetido = subprocess.run(cmd, capture_output=True)
            self.assertEqual(repetido.returncode, 2)
            g = Path(d) / "g.hcp"
            g.write_text(HCP)
            tour = Path(d) / "g.tour"
            guardar_tour(self.g, [0, 1, 2, 3], tour)
            ver = subprocess.run([sys.executable, str(BASE / "verificar.py"), str(g), str(tour)], capture_output=True)
            self.assertEqual(ver.returncode, 0, ver.stderr)
            tour.write_text(tour.read_text().replace("1\n2\n3\n4", "1\n3\n2\n4"))
            ver = subprocess.run([sys.executable, str(BASE / "verificar.py"), str(g), str(tour)], capture_output=True)
            self.assertEqual(ver.returncode, 1)

    def test_estadisticas_y_metricas(self):
        from reportar import curva_media, metricas_positivas, wilson
        filas = [{"algoritmo": "SA", "exito": 0}, {"algoritmo": "SA", "exito": 1}]
        m = metricas_positivas(filas)[0]
        self.assertEqual((m["TP"], m["FN"], m["FP"], m["TN"]), (1, 1, 0, 0))
        self.assertEqual(m["recall"], 0.5)
        self.assertAlmostEqual(m["F1"], 2 / 3)
        self.assertIsNone(metricas_positivas(filas[:1])[0]["precision"])
        lo, hi = wilson(0, 5)
        self.assertAlmostEqual(lo, 0)
        self.assertGreater(hi, 0)
        xs, ys = curva_media([[{"tiempo_s": 0.0, "costo": 4}, {"tiempo_s": 1.0, "costo": 0}]], "tiempo_s")
        self.assertEqual(ys[0], 4)
        self.assertEqual(ys[-1], 0)
        self.assertEqual(xs[-1], 1)


if __name__ == "__main__":
    unittest.main()
