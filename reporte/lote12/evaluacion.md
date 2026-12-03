# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph37.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.4 | 2.0 | 0.843 | 0.0087 | 20.0004 | N/D | 11794 |
| graph37.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 216 | 219.9 | 220.0 | 3.035 | 0.79674 | 20.0001 | N/D | 164780 |
| graph37.hcp | DE | 10 | 0.0 | 0.0–27.8 | 255 | 255.8 | 255.5 | 1.033 | 0.92681 | 20.0001 | N/D | 55664 |
| graph37.hcp | GA | 10 | 0.0 | 0.0–27.8 | 86 | 95.2 | 95.5 | 6.321 | 0.34493 | 20.0015 | N/D | 99962 |
| graph37.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 246 | 251 | 251.0 | 2.667 | 0.90942 | 20.0003 | N/D | 37936 |
| graph37.hcp | SA | 10 | 0.0 | 0.0–27.8 | 4 | 5.8 | 5.0 | 1.814 | 0.02101 | 20.0 | N/D | 1369929 |
| graph38.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.9 | 1.5 | 1.287 | 0.00674 | 20.0006 | N/D | 11818 |
| graph38.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 216 | 225.5 | 227.0 | 5.503 | 0.79965 | 20.0001 | N/D | 154389 |
| graph38.hcp | DE | 10 | 0.0 | 0.0–27.8 | 256 | 258.4 | 259.0 | 1.647 | 0.91631 | 20.0001 | N/D | 55738 |
| graph38.hcp | GA | 10 | 0.0 | 0.0–27.8 | 97 | 99.8 | 99.0 | 2.53 | 0.3539 | 20.0001 | N/D | 99687 |
| graph38.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 249 | 254.9 | 254.5 | 3.604 | 0.9039 | 20.0002 | N/D | 42618 |
| graph38.hcp | SA | 10 | 0.0 | 0.0–27.8 | 8 | 9.9 | 10.5 | 1.287 | 0.03511 | 20.0 | N/D | 1323653 |
| graph39.hcp | ACO | 10 | 10.0 | 1.8–40.4 | 0 | 1.6 | 1.5 | 0.966 | 0.00559 | 19.9582 | 19.5756 | 11637 |
| graph39.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 224 | 234.2 | 234.5 | 5.493 | 0.81888 | 20.0001 | N/D | 164670 |
| graph39.hcp | DE | 10 | 0.0 | 0.0–27.8 | 260 | 265.1 | 265.0 | 2.726 | 0.92692 | 20.0001 | N/D | 61297 |
| graph39.hcp | GA | 10 | 0.0 | 0.0–27.8 | 98 | 101.8 | 102.0 | 2.044 | 0.35594 | 20.0001 | N/D | 101799 |
| graph39.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 258 | 260.5 | 260.0 | 1.509 | 0.91084 | 20.0002 | N/D | 41228 |
| graph39.hcp | SA | 10 | 0.0 | 0.0–27.8 | 8 | 9.7 | 10.0 | 0.949 | 0.03392 | 20.0 | N/D | 1406161 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 3 | 1 | 33.33% | 1 | 30 |
| BEE | 3 | 0 | 0.00% | 0 | 30 |
| DE | 3 | 0 | 0.00% | 0 | 30 |
| GA | 3 | 0 | 0.00% | 0 | 30 |
| PSO | 3 | 0 | 0.00% | 0 | 30 |
| SA | 3 | 0 | 0.00% | 0 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **ACO**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=1, tiempo=179.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 1 | 0 | 29 | 0 | 1.0 | 0.03333333333333333 | 0.06451612903225806 |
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

