# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph10.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.6 | 2.0 | 0.516 | 0.01356 | 20.0003 | N/D | 28448 |
| graph10.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 54 | 57.9 | 57.0 | 3.247 | 0.49068 | 20.0001 | N/D | 383772 |
| graph10.hcp | DE | 10 | 0.0 | 0.0–27.8 | 86 | 91.1 | 90.0 | 3.348 | 0.77203 | 20.0001 | N/D | 148551 |
| graph10.hcp | GA | 10 | 0.0 | 0.0–27.8 | 27 | 29.5 | 29.0 | 1.354 | 0.25 | 20.0 | N/D | 179589 |
| graph10.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 92 | 95.3 | 95.5 | 2.497 | 0.80763 | 20.0013 | N/D | 110725 |
| graph10.hcp | SA | 10 | 20.0 | 5.7–51.0 | 0 | 0.9 | 1.0 | 0.568 | 0.00763 | 19.0138 | 15.0678 | 1301491 |
| graph11.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.9 | 2.0 | 0.738 | 0.01508 | 20.0003 | N/D | 26698 |
| graph11.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 61 | 65.7 | 66.0 | 2.869 | 0.52143 | 20.0 | N/D | 365517 |
| graph11.hcp | DE | 10 | 0.0 | 0.0–27.8 | 90 | 96.3 | 97.0 | 2.946 | 0.76429 | 20.0005 | N/D | 138886 |
| graph11.hcp | GA | 10 | 0.0 | 0.0–27.8 | 28 | 32.5 | 33.0 | 2.915 | 0.25794 | 20.0 | N/D | 209461 |
| graph11.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 95 | 100.9 | 101.5 | 3.414 | 0.80079 | 20.0002 | N/D | 101245 |
| graph11.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1.1 | 1.0 | 0.316 | 0.00873 | 20.0 | N/D | 1581501 |
| graph12.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 2 | 2.4 | 2.0 | 0.516 | 0.01818 | 20.0005 | N/D | 25672 |
| graph12.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 68 | 71.5 | 71.0 | 2.506 | 0.54167 | 20.0005 | N/D | 342207 |
| graph12.hcp | DE | 10 | 0.0 | 0.0–27.8 | 105 | 109.1 | 109.5 | 2.685 | 0.82652 | 20.0 | N/D | 138549 |
| graph12.hcp | GA | 10 | 0.0 | 0.0–27.8 | 29 | 33.4 | 33.0 | 2.797 | 0.25303 | 20.0 | N/D | 207986 |
| graph12.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 106 | 108.9 | 109.0 | 2.234 | 0.825 | 20.0001 | N/D | 95017 |
| graph12.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.00758 | 20.0 | N/D | 1511138 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 3 | 0 | 0.00% | 0 | 30 |
| BEE | 3 | 0 | 0.00% | 0 | 30 |
| DE | 3 | 0 | 0.00% | 0 | 30 |
| GA | 3 | 0 | 0.00% | 0 | 30 |
| PSO | 3 | 0 | 0.00% | 0 | 30 |
| SA | 3 | 1 | 33.33% | 2 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **SA**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=2, tiempo=178.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| BEE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| SA | 2 | 0 | 28 | 0 | 1.0 | 0.06666666666666667 | 0.125 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 3 grafos (0.300 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.

