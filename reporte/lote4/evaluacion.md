# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph13.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.9 | 2.0 | 0.876 | 0.01377 | 20.0005 | N/D | 22074 |
| graph13.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 74 | 78.5 | 78.5 | 2.461 | 0.56884 | 20.0 | N/D | 320542 |
| graph13.hcp | DE | 10 | 0.0 | 0.0–27.8 | 103 | 109.5 | 110.0 | 3.629 | 0.79348 | 20.0001 | N/D | 126072 |
| graph13.hcp | GA | 10 | 0.0 | 0.0–27.8 | 34 | 36.7 | 36.0 | 2.406 | 0.26594 | 20.0 | N/D | 184161 |
| graph13.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 110 | 113.5 | 114.0 | 2.224 | 0.82246 | 20.0001 | N/D | 90381 |
| graph13.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1.4 | 1.0 | 0.699 | 0.01014 | 20.0001 | N/D | 1440226 |
| graph14.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.9 | 2.0 | 0.876 | 0.01338 | 20.0003 | N/D | 24403 |
| graph14.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 75 | 80.7 | 81.0 | 3.093 | 0.56831 | 20.0 | N/D | 338341 |
| graph14.hcp | DE | 10 | 0.0 | 0.0–27.8 | 110 | 113.5 | 113.5 | 2.677 | 0.7993 | 20.0 | N/D | 132710 |
| graph14.hcp | GA | 10 | 0.0 | 0.0–27.8 | 34 | 38.2 | 39.0 | 2.616 | 0.26901 | 20.0001 | N/D | 185267 |
| graph14.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 112 | 116.4 | 115.5 | 4.033 | 0.81972 | 20.0001 | N/D | 96313 |
| graph14.hcp | SA | 10 | 10.0 | 1.8–40.4 | 0 | 1.2 | 1.0 | 0.632 | 0.00845 | 19.414 | 14.1397 | 1480626 |
| graph16.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.4 | 2.5 | 0.699 | 0.01538 | 20.0003 | N/D | 22620 |
| graph16.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 88 | 93 | 94.0 | 2.867 | 0.59615 | 20.0 | N/D | 309935 |
| graph16.hcp | DE | 10 | 0.0 | 0.0–27.8 | 128 | 132.2 | 132.5 | 2.53 | 0.84744 | 20.0001 | N/D | 115331 |
| graph16.hcp | GA | 10 | 0.0 | 0.0–27.8 | 37 | 41 | 40.0 | 4.163 | 0.26282 | 20.0 | N/D | 186338 |
| graph16.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 128 | 132.7 | 133.0 | 3.057 | 0.85064 | 20.0001 | N/D | 99570 |
| graph16.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.00641 | 20.0 | N/D | 1584985 |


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
| SA | 3 | 1 | 33.33% | 1 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **SA**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=1, tiempo=179.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| BEE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| SA | 1 | 0 | 29 | 0 | 1.0 | 0.03333333333333333 | 0.06451612903225806 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 3 grafos (0.300 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.

