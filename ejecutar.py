"""CLI de experimentación reproducible: uno o varios HCP, CSV, JSON y TOUR."""
import argparse
import csv
import hashlib
import inspect
import json
import platform
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from abejas import colonia_abejas
from aco import colonia_hormigas
from aptitud import costo, es_ciclo_hamiltoniano, es_permutacion
from control import entero, real
from diferencial import evolucion_diferencial
from genetico import algoritmo_genetico
from grafo import cargar_hcp, generar_grafo_sintetico, guardar_tour
from pso import pso
from recocido import recocido_simulado

FUNCIONES = {"SA": recocido_simulado, "GA": algoritmo_genetico,
             "ACO": colonia_hormigas, "BEE": colonia_abejas,
             "DE": evolucion_diferencial, "PSO": pso}
TODOS = list(FUNCIONES)
BASE = Path(__file__).resolve().parent
CAMPOS = ["id", "grafo", "algoritmo", "semilla", "n", "m", "costo_final",
          "costo_relativo", "exito", "iteraciones", "evaluaciones", "tiempo_s",
          "motivo_parada", "tour"]


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def guardar_json(ruta, datos):
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    temporal.replace(ruta)


def parser():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*", help="HCP o directorios con archivos .hcp")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--extra", type=int, default=2)
    ap.add_argument("--semilla-grafo", type=int, default=1729)
    ap.add_argument("--corridas", type=int, default=5)
    ap.add_argument("--semilla", type=int, default=0, help="primera semilla de corrida")
    ap.add_argument("--tiempo", type=float, default=20)
    ap.add_argument("--max-evaluaciones", type=int)
    ap.add_argument("--max-grafos", type=int, help="primeros N en orden numérico de nombre")
    ap.add_argument("--salida", type=Path, default=Path("resultados/resultados.csv"))
    ap.add_argument("--algoritmos", nargs="+", choices=TODOS, default=TODOS)
    ap.add_argument("--config", type=Path, help="JSON de parámetros específicos por algoritmo")
    ap.add_argument("--sobrescribir", action="store_true", help="reemplazar un experimento previo")
    ap.add_argument("--mostrar-ruta", action="store_true")
    # Compatibilidad con las opciones del avance; sólo se aplican si se indican.
    for nombre, tipo in (("T0", float), ("alfa", float), ("T_min", float),
                         ("max_iter", int), ("tam_pob", int),
                         ("generaciones", int), ("p_mut", float)):
        ap.add_argument("--" + nombre, type=tipo)
    return ap


def preparar_parametros(args):
    config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
    if not isinstance(config, dict) or set(config) - set(TODOS):
        raise ValueError("La configuración debe ser un objeto con claves SA, GA, ACO, BEE, DE, PSO")
    reservados = {"grafo", "semilla", "tiempo_max", "max_evaluaciones"}
    salida = {}
    for alg, fn in FUNCIONES.items():
        firma = inspect.signature(fn)
        parametros = {k: p.default for k, p in firma.parameters.items()
                      if p.default is not inspect.Parameter.empty}
        especificos = config.get(alg, {})
        if not isinstance(especificos, dict) or set(especificos) - (set(parametros) - reservados):
            raise ValueError(f"Parámetros desconocidos o reservados en {alg}")
        parametros.update(especificos)
        if alg == "SA":
            nombres = ("T0", "alfa", "T_min", "max_iter")
        elif alg == "GA":
            nombres = ("tam_pob", "generaciones", "p_mut")
        else:
            nombres = ()
        parametros.update({k: getattr(args, k) for k in nombres if getattr(args, k) is not None})
        parametros.update(tiempo_max=args.tiempo, max_evaluaciones=args.max_evaluaciones)
        parametros.pop("semilla")
        salida[alg] = parametros
    return salida


def orden_natural(ruta):
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", str(ruta))]


def main(argv=None):
    ap = parser()
    args = ap.parse_args(argv)
    try:
        entero("corridas", args.corridas)
        real("tiempo", args.tiempo, abierto=True)
        if args.max_evaluaciones is not None:
            entero("max_evaluaciones", args.max_evaluaciones)
        if args.max_grafos is not None:
            entero("max_grafos", args.max_grafos)
        if len(set(args.algoritmos)) != len(args.algoritmos):
            raise ValueError("No repitas algoritmos")
        if args.demo and args.archivos:
            raise ValueError("Elige --demo o archivos HCP")
        parametros = preparar_parametros(args)
        rutas = []
        for entrada in args.archivos:
            ruta = Path(entrada)
            candidatos = sorted(ruta.glob("*.hcp"), key=orden_natural) if ruta.is_dir() else [ruta]
            if not candidatos:
                raise ValueError(f"Directorio sin HCP: {ruta}")
            for f in candidatos:
                if not f.is_file():
                    raise ValueError(f"No existe: {f}")
                if f.resolve() not in rutas:
                    rutas.append(f.resolve())
        if args.max_grafos:
            rutas = rutas[:args.max_grafos]
        # Sin argumentos se conserva el modo demostración del avance.
        demo = args.demo or not args.archivos
        if demo:
            generar_grafo_sintetico(args.n, args.extra, args.semilla_grafo)
        if args.salida.suffix.lower() != ".csv":
            raise ValueError("--salida debe terminar en .csv")
        detalle = args.salida.with_name(args.salida.stem + "_detalle.json")
        historial = args.salida.with_name(args.salida.stem + "_historial.json")
        if not args.sobrescribir and any(p.exists() for p in (args.salida, detalle, historial)):
            raise ValueError("La salida ya existe. Elige otro nombre o usa --sobrescribir")
        # Valida parámetros antes de crear salidas usando un grafo completo trivial.
        from grafo import Grafo
        trivial = Grafo(3, [(0, 1), (1, 2), (2, 0)])
        for alg in args.algoritmos:
            FUNCIONES[alg](trivial, semilla=0, **parametros[alg])
    except (ValueError, OSError, TypeError) as exc:
        ap.error(str(exc))

    args.salida.parent.mkdir(parents=True, exist_ok=True)
    carpeta_tours = args.salida.parent / (args.salida.stem + "_tours")
    carpeta_tours.mkdir(exist_ok=True)
    experimento = {
        "version": 2, "fecha": datetime.now(ZoneInfo("America/Mexico_City")).isoformat(),
        "comando": [sys.executable, "ejecutar.py"] + (sys.argv[1:] if argv is None else argv),
        "python": sys.version, "plataforma": platform.platform(),
        "procesador": platform.processor(), "parametros": parametros,
        "semillas": list(range(args.semilla, args.semilla + args.corridas)),
        "fuentes_sha256": {p.name: sha256(p) for p in sorted(BASE.glob("*.py"))},
        "demo": {"n": args.n, "extra": args.extra, "semilla": args.semilla_grafo} if demo else None,
        "corridas": [], "completo": False,
        "nota_presupuesto": "Tiempo de búsqueda incluye inicialización. Una evaluación completa o delta cuenta como una evaluación; no tienen el mismo costo computacional. Se garantiza al menos una candidata."
    }
    guardar_json(detalle, experimento)
    hs = []
    fuentes = [None] if demo else rutas
    try:
        with args.salida.open("w", newline="", encoding="utf-8") as archivo_csv:
            writer = csv.DictWriter(archivo_csv, fieldnames=CAMPOS)
            writer.writeheader()
            for fuente in fuentes:
                if fuente is None:
                    g, _ = generar_grafo_sintetico(args.n, args.extra, args.semilla_grafo)
                    firma = hashlib.sha256(json.dumps(experimento["demo"], sort_keys=True).encode()).hexdigest()
                else:
                    g = cargar_hcp(fuente)
                    firma = sha256(fuente)
                print(g, flush=True)
                for alg in args.algoritmos:
                    for semilla in experimento["semillas"]:
                        r = FUNCIONES[alg](g, semilla=semilla, **parametros[alg])
                        if not es_permutacion(g, r["ruta"]) or costo(g, r["ruta"]) != r["costo"]:
                            raise RuntimeError(f"Resultado interno inválido: {alg}")
                        exito = es_ciclo_hamiltoniano(g, r["ruta"])
                        seguro = re.sub(r"[^a-zA-Z0-9_-]", "_", g.nombre)
                        identificador = f"{seguro}_{firma[:8]}_{alg}_s{semilla}"
                        tour = carpeta_tours / (identificador + ".tour")
                        if exito:
                            guardar_tour(g, r["ruta"], tour)
                        elif tour.exists():
                            tour.unlink()
                        fila = dict(zip(CAMPOS, [identificador, g.nombre, alg, semilla, g.n,
                            g.num_aristas, r["costo"], r["costo"] / g.n, int(exito),
                            r["iteraciones"], r["evaluaciones"], r["tiempo"],
                            r["motivo_parada"], str(tour.relative_to(args.salida.parent)) if exito else ""]))
                        writer.writerow(fila)
                        archivo_csv.flush()
                        registro = {**fila, "archivo_grafo": str(fuente) if fuente else None,
                                    "grafo_sha256": firma, "ruta_base0": r["ruta"],
                                    "ruta_base1": [v + 1 for v in r["ruta"]],
                                    "parametros": {**parametros[alg], "semilla": semilla},
                                    "historial": r["historial"]}
                        experimento["corridas"].append(registro)
                        hs.append({"grafo": g.nombre, "algoritmo": alg, "semilla": semilla,
                                   "id": identificador, "historial": r["historial"]})
                        guardar_json(detalle, experimento)
                        guardar_json(historial, hs)
                        print(f"  {alg} semilla={semilla}: costo={r['costo']} éxito={exito} "
                              f"evaluaciones={r['evaluaciones']} t={r['tiempo']:.3f}s "
                              f"parada={r['motivo_parada']}", flush=True)
                        if args.mostrar_ruta:
                            print("  Ruta (1..n; cierre implícito):", registro["ruta_base1"])
        experimento["completo"] = True
        guardar_json(detalle, experimento)
    except (ValueError, OSError, KeyboardInterrupt) as exc:
        print(f"Experimento interrumpido: {exc}. Se conservan las corridas terminadas.", file=sys.stderr)
        return 1
    print(f"Guardado: {args.salida} y {detalle}")
    print(f"Reporte: python3 reportar.py {args.salida} --carpeta {args.salida.parent / 'reporte'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
