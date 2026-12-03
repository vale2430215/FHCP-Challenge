# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph34.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.2 | 2.0 | 1.549 | 0.00853 | 20.0006 | N/D | 14032 |
| graph34.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 193 | 201.5 | 201.5 | 4.743 | 0.78101 | 20.0 | N/D | 203204 |
| graph34.hcp | DE | 10 | 0.0 | 0.0–27.8 | 234 | 236.7 | 236.5 | 1.889 | 0.91744 | 20.0001 | N/D | 76882 |
| graph34.hcp | GA | 10 | 0.0 | 0.0–27.8 | 72 | 81.7 | 81.5 | 5.1 | 0.31667 | 20.0001 | N/D | 125306 |
| graph34.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 225 | 232.5 | 232.5 | 3.629 | 0.90116 | 20.0001 | N/D | 52632 |
| graph34.hcp | SA | 10 | 0.0 | 0.0–27.8 | 4 | 5.9 | 6.0 | 1.729 | 0.02287 | 20.0 | N/D | 1589941 |
| graph35.hcp | ACO | 10 | 10.0 | 1.8–40.4 | 0 | 1.5 | 1.5 | 0.85 | 0.00573 | 18.5383 | 5.3744 | 12521 |
| graph35.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 195 | 204.2 | 206.0 | 5.432 | 0.77939 | 20.0 | N/D | 198552 |
| graph35.hcp | DE | 10 | 0.0 | 0.0–27.8 | 238 | 242.4 | 242.5 | 2.591 | 0.92519 | 20.0001 | N/D | 75625 |
| graph35.hcp | GA | 10 | 0.0 | 0.0–27.8 | 80 | 84.4 | 85.0 | 2.547 | 0.32214 | 20.0001 | N/D | 121263 |
| graph35.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 230 | 236.6 | 236.5 | 3.239 | 0.90305 | 20.0001 | N/D | 51820 |
| graph35.hcp | SA | 10 | 0.0 | 0.0–27.8 | 5 | 6.9 | 6.5 | 1.969 | 0.02634 | 20.0 | N/D | 1588321 |
| graph36.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.5 | 1.5 | 0.527 | 0.00556 | 20.0006 | N/D | 12467 |
| graph36.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 206 | 212.4 | 212.0 | 3.777 | 0.78667 | 20.0 | N/D | 191202 |
| graph36.hcp | DE | 10 | 0.0 | 0.0–27.8 | 253 | 254.7 | 254.5 | 1.059 | 0.94333 | 20.0001 | N/D | 70901 |
| graph36.hcp | GA | 10 | 0.0 | 0.0–27.8 | 80 | 89.9 | 90.0 | 4.458 | 0.33296 | 20.0001 | N/D | 116815 |
| graph36.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 241 | 244.1 | 243.5 | 3.281 | 0.90407 | 20.0002 | N/D | 45275 |
| graph36.hcp | SA | 10 | 0.0 | 0.0–27.8 | 5 | 7.1 | 7.0 | 1.197 | 0.0263 | 20.0 | N/D | 1571112 |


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

