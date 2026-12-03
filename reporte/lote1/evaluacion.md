# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph4.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.0119 | 20.0002 | N/D | 41827 |
| graph4.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 29 | 32 | 32.0 | 1.414 | 0.38095 | 20.0 | N/D | 561643 |
| graph4.hcp | DE | 10 | 0.0 | 0.0–27.8 | 49 | 54 | 55.5 | 3.916 | 0.64286 | 20.0 | N/D | 239477 |
| graph4.hcp | GA | 10 | 0.0 | 0.0–27.8 | 14 | 18 | 19.0 | 2.357 | 0.21429 | 20.0 | N/D | 293791 |
| graph4.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 56 | 60.7 | 61.5 | 2.312 | 0.72262 | 20.0001 | N/D | 162084 |
| graph4.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.0119 | 20.0 | N/D | 1709817 |
| graph5.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.01111 | 20.0003 | N/D | 40005 |
| graph5.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 33 | 35.5 | 36.0 | 2.068 | 0.39444 | 20.0 | N/D | 489197 |
| graph5.hcp | DE | 10 | 0.0 | 0.0–27.8 | 53 | 60 | 59.5 | 4.216 | 0.66667 | 20.0 | N/D | 216802 |
| graph5.hcp | GA | 10 | 0.0 | 0.0–27.8 | 16 | 19.8 | 18.0 | 3.736 | 0.22 | 20.0 | N/D | 285340 |
| graph5.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 64 | 67 | 67.0 | 1.491 | 0.74444 | 20.0001 | N/D | 160520 |
| graph5.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.01111 | 20.0 | N/D | 1647563 |
| graph6.hcp | ACO | 10 | 20.0 | 5.7–51.0 | 0 | 0.8 | 1.0 | 0.422 | 0.00851 | 16.2804 | 1.4013 | 32067 |
| graph6.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 35 | 39.3 | 39.5 | 1.947 | 0.41809 | 20.0 | N/D | 487665 |
| graph6.hcp | DE | 10 | 0.0 | 0.0–27.8 | 60 | 65.6 | 66.0 | 2.413 | 0.69787 | 20.0 | N/D | 203942 |
| graph6.hcp | GA | 10 | 0.0 | 0.0–27.8 | 17 | 19.1 | 19.5 | 2.079 | 0.20319 | 20.0 | N/D | 285184 |
| graph6.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 70 | 72.8 | 73.0 | 1.814 | 0.77447 | 20.0001 | N/D | 158587 |
| graph6.hcp | SA | 10 | 50.0 | 23.7–76.3 | 0 | 0.5 | 0.5 | 0.527 | 0.00532 | 15.465 | 10.93 | 1309788 |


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
| SA | 3 | 1 | 33.33% | 5 | 30 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **SA**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=7, tiempo=173.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 2 | 0 | 28 | 0 | 1.0 | 0.06666666666666667 | 0.125 |
| BEE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 30 | 0 | N/D | 0.0 | 0.0 |
| SA | 5 | 0 | 25 | 0 | 1.0 | 0.16666666666666666 | 0.2857142857142857 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 3 grafos (0.300 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.

