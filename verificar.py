"""Verificación independiente de una ruta TOUR o de las candidatas de un JSON."""
import argparse
import json
from pathlib import Path
from aptitud import costo, es_ciclo_hamiltoniano, es_permutacion
from grafo import cargar_hcp
from ejecutar import sha256


def leer_tour(ruta):
    valores, en_ruta = [], False
    for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
        if linea.strip().upper() == "TOUR_SECTION":
            en_ruta = True
        elif en_ruta:
            for valor in linea.split():
                if valor.upper() in ("-1", "EOF"):
                    return valores
                valores.append(int(valor) - 1)
    raise ValueError("TOUR_SECTION o terminador ausente")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("grafo")
    ap.add_argument("ruta", type=Path)
    ap.add_argument("--algoritmo")
    ap.add_argument("--semilla", type=int)
    ap.add_argument("--permitir-candidatas", action="store_true",
                    help="aceptar permutaciones/costos consistentes aunque costo > 0")
    args = ap.parse_args()
    try:
        g = cargar_hcp(args.grafo)
        if args.ruta.suffix.lower() == ".tour":
            registros = [{"id": args.ruta.name, "ruta_base0": leer_tour(args.ruta)}]
        else:
            datos = json.loads(args.ruta.read_text(encoding="utf-8"))
            registros = [r for r in datos["corridas"] if r["grafo_sha256"] == sha256(args.grafo)
                         and (args.algoritmo is None or r["algoritmo"] == args.algoritmo)
                         and (args.semilla is None or r["semilla"] == args.semilla)]
        if not registros:
            raise ValueError("No hay corridas que coincidan con el grafo y filtros")
        todos = True
        for r in registros:
            ruta = r["ruta_base0"]
            perm = es_permutacion(g, ruta)
            c = costo(g, ruta) if perm else None
            exito = es_ciclo_hamiltoniano(g, ruta)
            consistente = perm and c == r.get("costo_final", c) and int(exito) == r.get("exito", int(exito))
            if "ruta_base1" in r:
                consistente = consistente and r["ruta_base1"] == [v + 1 for v in ruta]
            correcto = consistente and (args.permitir_candidatas or exito)
            print(f"{r['id']}: permutación={perm}, costo={c}, ciclo={exito}, consistente={consistente}")
            todos = todos and correcto
        return 0 if todos else 1
    except (ValueError, KeyError, TypeError, OSError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
