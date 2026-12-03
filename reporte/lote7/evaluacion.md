# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph23.hcp | ACO | 10 | 30.0 | 10.8–60.3 | 0 | 1.6 | 1.5 | 1.578 | 0.00842 | 17.9598 | 13.1961 | 14006 |
| graph23.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 119 | 125.4 | 125.0 | 3.026 | 0.66 | 20.0 | N/D | 260374 |
| graph23.hcp | DE | 10 | 0.0 | 0.0–27.8 | 172 | 175.2 | 176.0 | 1.549 | 0.92211 | 20.001 | N/D | 92318 |
| graph23.hcp | GA | 10 | 0.0 | 0.0–27.8 | 55 | 56.4 | 55.5 | 1.897 | 0.29684 | 20.0001 | N/D | 146076 |
| graph23.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 162 | 164.4 | 164.5 | 1.776 | 0.86526 | 20.0001 | N/D | 65790 |
| graph23.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 2.6 | 3.0 | 1.35 | 0.01368 | 20.0 | N/D | 1481547 |
| graph24.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.7 | 1.5 | 0.823 | 0.00859 | 20.0006 | N/D | 16657 |
| graph24.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 129 | 134.7 | 135.0 | 3.592 | 0.6803 | 20.0001 | N/D | 235454 |
| graph24.hcp | DE | 10 | 0.0 | 0.0–27.8 | 171 | 175.4 | 175.5 | 3.273 | 0.88586 | 20.0001 | N/D | 87367 |
| graph24.hcp | GA | 10 | 0.0 | 0.0–27.8 | 53 | 59.7 | 59.5 | 5.165 | 0.30152 | 20.0001 | N/D | 143135 |
| graph24.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 172 | 174.7 | 174.0 | 2.627 | 0.88232 | 20.0001 | N/D | 64419 |
| graph24.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 3.2 | 3.5 | 1.229 | 0.01616 | 20.0 | N/D | 1502697 |
| graph25.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.9 | 3.0 | 0.994 | 0.01422 | 20.0005 | N/D | 17465 |
| graph25.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 137 | 140 | 138.0 | 3.197 | 0.68627 | 20.0001 | N/D | 248856 |
| graph25.hcp | DE | 10 | 0.0 | 0.0–27.8 | 180 | 181.7 | 181.5 | 1.636 | 0.89069 | 20.0001 | N/D | 89599 |
| graph25.hcp | GA | 10 | 0.0 | 0.0–27.8 | 55 | 61.3 | 62.5 | 4.322 | 0.30049 | 20.0 | N/D | 142427 |
| graph25.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 178 | 179.4 | 179.5 | 1.174 | 0.87941 | 20.0001 | N/D | 60771 |
| graph25.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1.4 | 1.0 | 0.516 | 0.00686 | 20.0001 | N/D | 1495805 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 3 | 1 | 33.33% | 3 | 30 |
| BEE | 3 | 0 | 0.00% | 0 | 30 |
| DE | 3 | 0 | 0.00% | 0 | 30 |
| GA | 3 | 0 | 0.00% | 0 | 30 |
| PSO | 3 | 0 | 0.00% | 0 | 30 |
| SA | 3 | 0 | 0.00% | 0 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **ACO**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=3, tiempo=177.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 3 | 0 | 27 | 0 | 1.0 | 0.1 | 0.18181818181818182 |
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

