# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph31.hcp | ACO | 10 | 20.0 | 5.7–51.0 | 0 | 1.1 | 1.0 | 0.738 | 0.00462 | 18.463 | 12.3122 | 13574 |
| graph31.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 168 | 176 | 178.0 | 4.346 | 0.7395 | 20.0001 | N/D | 229494 |
| graph31.hcp | DE | 10 | 0.0 | 0.0–27.8 | 211 | 216.3 | 217.0 | 2.452 | 0.90882 | 20.0001 | N/D | 82057 |
| graph31.hcp | GA | 10 | 0.0 | 0.0–27.8 | 68 | 74.7 | 73.5 | 4.218 | 0.31387 | 20.0001 | N/D | 133862 |
| graph31.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 209 | 213.4 | 214.0 | 3.373 | 0.89664 | 20.0001 | N/D | 57124 |
| graph31.hcp | SA | 10 | 0.0 | 0.0–27.8 | 4 | 5.9 | 5.5 | 1.37 | 0.02479 | 20.0 | N/D | 1527030 |
| graph32.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.3 | 1.0 | 0.675 | 0.00528 | 20.0005 | N/D | 21687 |
| graph32.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 179 | 182.7 | 182.0 | 2.83 | 0.74268 | 20.0 | N/D | 342543 |
| graph32.hcp | DE | 10 | 0.0 | 0.0–27.8 | 218 | 222.1 | 221.5 | 2.644 | 0.90285 | 20.0001 | N/D | 114296 |
| graph32.hcp | GA | 10 | 0.0 | 0.0–27.8 | 69 | 76.2 | 77.5 | 3.706 | 0.30976 | 20.0 | N/D | 204649 |
| graph32.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 218 | 221.2 | 220.5 | 2.936 | 0.89919 | 20.0001 | N/D | 83648 |
| graph32.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 3.5 | 3.0 | 1.509 | 0.01423 | 20.0 | N/D | 2448487 |
| graph33.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2 | 2.0 | 0.667 | 0.00794 | 20.0007 | N/D | 18542 |
| graph33.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 185 | 190.7 | 190.5 | 3.86 | 0.75675 | 20.0 | N/D | 266249 |
| graph33.hcp | DE | 10 | 0.0 | 0.0–27.8 | 220 | 224.4 | 225.0 | 3.062 | 0.89048 | 20.0001 | N/D | 102587 |
| graph33.hcp | GA | 10 | 0.0 | 0.0–27.8 | 71 | 79.5 | 80.0 | 3.979 | 0.31548 | 20.0001 | N/D | 175270 |
| graph33.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 220 | 225.8 | 226.0 | 2.936 | 0.89603 | 20.0002 | N/D | 69924 |
| graph33.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1.4 | 1.0 | 0.699 | 0.00556 | 20.0 | N/D | 2333734 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 3 | 1 | 33.33% | 2 | 30 |
| BEE | 3 | 0 | 0.00% | 0 | 30 |
| DE | 3 | 0 | 0.00% | 0 | 30 |
| GA | 3 | 0 | 0.00% | 0 | 30 |
| PSO | 3 | 0 | 0.00% | 0 | 30 |
| SA | 3 | 0 | 0.00% | 0 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **ACO**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=2, tiempo=178.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 2 | 0 | 28 | 0 | 1.0 | 0.06666666666666667 | 0.125 |
| BEE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| SA | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 3 grafos (0.300 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.

