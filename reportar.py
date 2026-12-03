"""Tablas, gráficos y evaluación de resultados reales; no requiere pandas."""
import argparse
import csv
import json
import math
import re
import statistics as st
from collections import defaultdict
from pathlib import Path

COLORES = {"SA": "#2374ab", "GA": "#dd6e42", "ACO": "#159477",
           "BEE": "#c49313", "DE": "#b85b91", "PSO": "#7154ad"}
FHCP = "https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/"


def wilson(exitos, n):
    z = 1.959963984540054
    p = exitos / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    margen = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0, centro - margen), min(1, centro + margen)


def leer_csv(rutas):
    filas = []
    ids = set()
    for ruta in rutas:
        with Path(ruta).open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                # Permite consultar el histórico, sin inventar datos que no guardó.
                for k in ("semilla", "costo_final", "exito", "iteraciones", "n", "m", "evaluaciones"):
                    if r.get(k, "") != "":
                        r[k] = int(r[k])
                r["tiempo_s"] = float(r["tiempo_s"])
                if "id" in r:
                    if r["id"] in ids:
                        raise ValueError("Corrida duplicada: " + r["id"])
                    ids.add(r["id"])
                filas.append(r)
    if not filas:
        raise ValueError("No hay corridas en los CSV")
    return filas


def tabla_md(encabezado, filas):
    return ("| " + " | ".join(encabezado) + " |\n|" + "|".join("---" for _ in encabezado)
            + "|\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in filas) + "\n")


def resumir(filas):
    grupos = defaultdict(list)
    for r in filas:
        grupos[(r["grafo"], r["algoritmo"])].append(r)
    tabla = []
    for (g, a), rs in sorted(grupos.items()):
        costos = [r["costo_final"] for r in rs]
        tiempos_exito = [r["tiempo_s"] for r in rs if r["exito"]]
        exitos = sum(r["exito"] for r in rs)
        lo, hi = wilson(exitos, len(rs))
        tabla.append([g, a, len(rs), round(100 * exitos / len(rs), 2),
                      f"{100 * lo:.1f}–{100 * hi:.1f}", min(costos), round(st.mean(costos), 3),
                      round(st.median(costos), 3), round(st.stdev(costos), 3) if len(rs) > 1 else "N/D",
                      round(st.mean(r["costo_final"] / r["n"] for r in rs), 5) if all("n" in r for r in rs) else "N/D",
                      round(st.mean(r["tiempo_s"] for r in rs), 4),
                      round(st.mean(tiempos_exito), 4) if tiempos_exito else "N/D",
                      round(st.mean(r["evaluaciones"] for r in rs)) if all("evaluaciones" in r for r in rs) else "N/D"])
    return tabla


def metricas_positivas(filas):
    """Interpretación explícita: emitir certificado válido = predicción positiva.

    Todos los casos deben ser conocidos hamiltonianos. Un timeout es un fallo
    de detección para esta métrica, nunca una prueba de no hamiltonicidad.
    """
    resultado = []
    for alg in sorted({r["algoritmo"] for r in filas}):
        rs = [r for r in filas if r["algoritmo"] == alg]
        tp, fp, tn = sum(r["exito"] for r in rs), 0, 0
        fn = len(rs) - tp
        resultado.append({"algoritmo": alg, "TP": tp, "FP": fp, "FN": fn, "TN": tn,
                          "precision": 1.0 if tp else None, "recall": tp / len(rs),
                          "F1": 2 * tp / (2 * tp + fn), "especificidad": None})
    return resultado


def nombre_seguro(nombre):
    return re.sub(r"[^a-zA-Z0-9_-]", "_", nombre)


def leer_historiales(rutas):
    historiales = []
    for ruta in rutas:
        p = Path(ruta).with_name(Path(ruta).stem + "_historial.json")
        if p.exists():
            for r in json.loads(p.read_text(encoding="utf-8")):
                if r["historial"] and isinstance(r["historial"][0], dict):
                    historiales.append(r)
                else:
                    print(f"Aviso: historial antiguo de {r['algoritmo']}; no contiene tiempos/evaluaciones reales")
        else:
            print(f"Aviso: falta {p}; se omite esa convergencia")
    return historiales


def curva_media(hists, eje, puntos=150):
    xmax = max(h[-1][eje] for h in hists)
    xs = [xmax * i / puntos for i in range(puntos + 1)]
    ys = []
    for h in hists:
        fila, k = [], 0
        for x in xs:
            while k + 1 < len(h) and h[k + 1][eje] <= x:
                k += 1
            fila.append(h[k]["costo"])
        ys.append(fila)
    return xs, [st.mean(c) for c in zip(*ys)]


def graficas(filas, historiales, carpeta):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise ValueError("Instala dependencias: python -m pip install -r requirements.txt") from exc
    plt.rcParams.update({"figure.facecolor": "#fafaf7", "axes.facecolor": "#fafaf7",
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.alpha": 0.2, "font.size": 10})
    for g in sorted({r["grafo"] for r in filas}):
        algs = sorted({r["algoritmo"] for r in filas if r["grafo"] == g})
        datos = [[r["costo_final"] for r in filas if r["grafo"] == g and r["algoritmo"] == a] for a in algs]
        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.boxplot(datos, tick_labels=algs, showfliers=False)
        for i, a in enumerate(algs, 1):
            ax.scatter([i + (k - (len(datos[i-1])-1)/2) * 0.035 for k in range(len(datos[i-1]))],
                       datos[i-1], color=COLORES[a], s=22, zorder=3)
        ax.set(title=f"Costo final · {g}", ylabel="Conexiones inexistentes (0 = ciclo válido)", ylim=(0, None))
        fig.tight_layout()
        fig.savefig(carpeta / f"costos_{nombre_seguro(g)}.png", dpi=160)
        plt.close(fig)
        fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
        for ax, campo, titulo in ((axes[0], "exito", "Éxito (%)"), (axes[1], "tiempo_s", "Tiempo medio de búsqueda (s)")):
            valores = [st.mean(r[campo] for r in filas if r["grafo"] == g and r["algoritmo"] == a) * (100 if campo == "exito" else 1) for a in algs]
            ax.bar(algs, valores, color=[COLORES[a] for a in algs])
            ax.set_title(titulo)
            ax.set_ylim(0, 110 if campo == "exito" else max(max(valores) * 1.25, 0.01))
            for i, v in enumerate(valores):
                ax.text(i, v, f"{v:.2f}", ha="center", va="bottom", fontsize=9)
        fig.suptitle(g)
        fig.tight_layout()
        fig.savefig(carpeta / f"tiempo_exito_{nombre_seguro(g)}.png", dpi=160)
        plt.close(fig)
        hs = [h for h in historiales if h["grafo"] == g]
        if hs:
            fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
            for ax, eje, titulo in ((axes[0], "tiempo_s", "Tiempo de búsqueda (s)"),
                                    (axes[1], "evaluaciones", "Evaluaciones (completas o delta)")):
                for a in algs:
                    hists = [h["historial"] for h in hs if h["algoritmo"] == a]
                    if hists:
                        xs, media = curva_media(hists, eje)
                        ax.plot(xs, media, color=COLORES[a], label=a, linewidth=1.8)
                ax.set(xlabel=titulo, ylabel="Mejor costo medio", ylim=(0, None))
                ax.legend(ncols=2)
            fig.suptitle(f"Convergencia · {g}")
            fig.tight_layout()
            fig.savefig(carpeta / f"convergencia_{nombre_seguro(g)}.png", dpi=160)
            plt.close(fig)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv", nargs="+", type=Path)
    ap.add_argument("--carpeta", type=Path, default=Path("reporte"))
    ap.add_argument("--fhcp", action="store_true", help="declarar que todas las entradas pertenecen al FHCP")
    ap.add_argument("--positivos-conocidos", action="store_true", help="calcular métricas sobre casos conocidos hamiltonianos")
    args = ap.parse_args()
    try:
        filas = leer_csv(args.csv)
        hs = leer_historiales(args.csv)
        tabla = resumir(filas)
        encabezado = ["Grafo", "Algoritmo", "Corridas", "Éxito %", "IC Wilson 95 %",
                      "Costo mín", "Costo medio", "Mediana", "Desv. muestral",
                      "Costo/n", "Tiempo medio s", "Tiempo al éxito s", "Evaluaciones medias"]
        args.carpeta.mkdir(parents=True, exist_ok=True)
        with (args.carpeta / "tabla_resumen.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(encabezado)
            w.writerows(tabla)
        md = tabla_md(encabezado, tabla)
        (args.carpeta / "tabla_resumen.md").write_text(md, encoding="utf-8")
        graficas(filas, hs, args.carpeta)
        informe = ["# Evaluación experimental", "", "Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.", "", md,
                   "La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.",
                   "El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.",
                   "Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).",
                   "Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.", "",
                   "## Cobertura y comportamiento observado", ""]
        cobertura = []
        for a in sorted({r["algoritmo"] for r in filas}):
            rs = [r for r in filas if r["algoritmo"] == a]
            grafos = {r["grafo"] for r in rs}
            resueltos = {r["grafo"] for r in rs if r["exito"]}
            cobertura.append([a, len(grafos), len(resueltos), f"{100 * len(resueltos)/len(grafos):.2f}%",
                              sum(r["exito"] for r in rs), len(rs)])
        informe.append(tabla_md(["Algoritmo", "Grafos probados", "Resueltos ≥1 vez", "Cobertura del subconjunto", "Corridas exitosas", "Corridas"], cobertura))
        # Ranking por éxito; desempate por costo relativo si hay dimensiones.
        todos_n = all("n" in r for r in filas)
        ranking = sorted({r["algoritmo"] for r in filas}, key=lambda a: (
            -st.mean(r["exito"] for r in filas if r["algoritmo"] == a),
            st.mean(r["costo_final"] / r["n"] if todos_n else r["costo_final"] for r in filas if r["algoritmo"] == a)))
        informe.append(f"En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo {'relativo' if todos_n else 'absoluto'} medio es **{ranking[0]}**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.")
        motivos = defaultdict(int)
        for r in filas:
            motivos[r.get("motivo_parada", "no registrado")] += 1
        informe += ["", "Motivos de parada: " + ", ".join(f"{k}={v}" for k, v in sorted(motivos.items())) + "."]
        if args.fhcp or args.positivos_conocidos:
            metricas = metricas_positivas(filas)
            (args.carpeta / "metricas_positivos.json").write_text(json.dumps(metricas, ensure_ascii=False, indent=2), encoding="utf-8")
            informe += ["", "## Precisión, recall y F1 en casos positivos conocidos", "",
                        "Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.", "",
                        tabla_md(["Algoritmo", "TP", "FP", "FN", "TN", "Precisión", "Recall", "F1"],
                                 [[m[k] if m[k] is not None else "N/D" for k in ("algoritmo", "TP", "FP", "FN", "TN", "precision", "recall", "F1")] for m in metricas]),
                        "Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos."]
        if args.fhcp:
            n_grafos = len({r["grafo"] for r in filas})
            informe += ["", "## Contraste con el FHCP", "",
                        f"La [página oficial]({FHCP}) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.",
                        f"Aquí se probaron {n_grafos} grafos ({100*n_grafos/1001:.3f} % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.",
                        "No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.",
                        "En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal."]
        informe += ["", "## Evidencias", "",
                    "Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.", ""]
        (args.carpeta / "evaluacion.md").write_text("\n\n".join(informe), encoding="utf-8")
        print(md)
        print(f"Reportes en {args.carpeta.resolve()}")
        return 0
    except (OSError, ValueError, KeyError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
