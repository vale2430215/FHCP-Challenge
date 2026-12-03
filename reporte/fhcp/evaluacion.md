# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph1.hcp | ACO | 5 | 0.0 | 0.0–43.4 | 1 | 1 | 1 | 0.0 | 0.01515 | 2.0001 | N/D | 15840 |
| graph1.hcp | BEE | 5 | 0.0 | 0.0–43.4 | 19 | 21.4 | 22 | 1.949 | 0.32424 | 2.0 | N/D | 167902 |
| graph1.hcp | DE | 5 | 0.0 | 0.0–43.4 | 42 | 45.2 | 46 | 2.28 | 0.68485 | 2.0 | N/D | 44835 |
| graph1.hcp | GA | 5 | 0.0 | 0.0–43.4 | 12 | 13.2 | 12 | 2.168 | 0.2 | 2.0 | N/D | 85378 |
| graph1.hcp | PSO | 5 | 0.0 | 0.0–43.4 | 41 | 44.2 | 44 | 2.95 | 0.6697 | 2.0 | N/D | 41509 |
| graph1.hcp | SA | 5 | 0.0 | 0.0–43.4 | 12 | 14.6 | 16 | 2.408 | 0.22121 | 2.0 | N/D | 411099 |
| graph2.hcp | ACO | 5 | 60.0 | 23.1–88.2 | 0 | 0.4 | 0 | 0.548 | 0.00571 | 1.4545 | 1.0908 | 10333 |
| graph2.hcp | BEE | 5 | 0.0 | 0.0–43.4 | 22 | 23.2 | 23 | 0.837 | 0.33143 | 2.0 | N/D | 158106 |
| graph2.hcp | DE | 5 | 0.0 | 0.0–43.4 | 43 | 46 | 46 | 2.55 | 0.65714 | 2.0 | N/D | 41872 |
| graph2.hcp | GA | 5 | 0.0 | 0.0–43.4 | 13 | 15.2 | 15 | 1.483 | 0.21714 | 2.0 | N/D | 85145 |
| graph2.hcp | PSO | 5 | 0.0 | 0.0–43.4 | 46 | 47.2 | 47 | 1.643 | 0.67429 | 2.0 | N/D | 38236 |
| graph2.hcp | SA | 5 | 0.0 | 0.0–43.4 | 7 | 12.8 | 11 | 7.662 | 0.18286 | 2.0 | N/D | 426888 |
| graph3.hcp | ACO | 5 | 0.0 | 0.0–43.4 | 1 | 1 | 1 | 0.0 | 0.01282 | 2.0001 | N/D | 13101 |
| graph3.hcp | BEE | 5 | 0.0 | 0.0–43.4 | 26 | 29.8 | 30 | 2.28 | 0.38205 | 2.0 | N/D | 152200 |
| graph3.hcp | DE | 5 | 0.0 | 0.0–43.4 | 57 | 59.8 | 60 | 1.924 | 0.76667 | 2.0 | N/D | 39404 |
| graph3.hcp | GA | 5 | 0.0 | 0.0–43.4 | 18 | 20.2 | 20 | 1.483 | 0.25897 | 2.0 | N/D | 81733 |
| graph3.hcp | PSO | 5 | 0.0 | 0.0–43.4 | 50 | 56.4 | 56 | 4.393 | 0.72308 | 2.0 | N/D | 36223 |
| graph3.hcp | SA | 5 | 0.0 | 0.0–43.4 | 13 | 17.2 | 15 | 5.215 | 0.22051 | 2.0 | N/D | 433309 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 3 | 1 | 33.33% | 3 | 15 |
| BEE | 3 | 0 | 0.00% | 0 | 15 |
| DE | 3 | 0 | 0.00% | 0 | 15 |
| GA | 3 | 0 | 0.00% | 0 | 15 |
| PSO | 3 | 0 | 0.00% | 0 | 15 |
| SA | 3 | 0 | 0.00% | 0 | 15 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **ACO**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=3, tiempo=87.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 3 | 0 | 12 | 0 | 1.0 | 0.2 | 0.3333333333333333 |
| BEE | 0 | 0 | 15 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 15 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 15 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 15 | 0 | N/D | 0.0 | 0.0 |
| SA | 0 | 0 | 15 | 0 | N/D | 0.0 | 0.0 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 3 grafos (0.300 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte el [informe técnico](../../INFORME_TECNICO.md) para fundamentos y el [README](../../README.md) para reproducir el procedimiento.

