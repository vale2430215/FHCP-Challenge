# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph3.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.01282 | 20.0017 | N/D | 46230 |
| graph3.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 23 | 27.7 | 28.5 | 2.452 | 0.35513 | 20.0 | N/D | 542896 |
| graph3.hcp | DE | 10 | 0.0 | 0.0–27.8 | 44 | 49.3 | 50.5 | 3.268 | 0.63205 | 20.0 | N/D | 216002 |
| graph3.hcp | GA | 10 | 0.0 | 0.0–27.8 | 13 | 17.5 | 18.0 | 2.273 | 0.22436 | 20.0 | N/D | 315028 |
| graph3.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 50 | 56.3 | 56.5 | 3.622 | 0.72179 | 20.0001 | N/D | 174095 |
| graph3.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 1 | 1.0 | 0.0 | 0.01282 | 20.0 | N/D | 1813386 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 1 | 0 | 0.00% | 0 | 10 |
| BEE | 1 | 0 | 0.00% | 0 | 10 |
| DE | 1 | 0 | 0.00% | 0 | 10 |
| GA | 1 | 0 | 0.00% | 0 | 10 |
| PSO | 1 | 0 | 0.00% | 0 | 10 |
| SA | 1 | 0 | 0.00% | 0 | 10 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **SA**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: tiempo=60.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |
| BEE | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |
| DE | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |
| GA | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |
| PSO | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |
| SA | 0 | 0 | 10 | 0 | N/D | 0.0 | 0.0 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Contraste con el FHCP



La [página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/) publica 1,001 instancias conocidas hamiltonianas y una mejor entrega de la competición de 985 grafos resueltos (98.40 %). Ese indicador cuenta instancias distintas, no corridas.

Aquí se probaron 1 grafos (0.100 % del conjunto). Las coberturas de la tabla se refieren sólo a ese subconjunto. El costo óptimo conocido de cada instancia es 0; el costo final mide la brecha absoluta a ese objetivo, sin dividir por cero.

No se ejecutaron los programas del equipo ganador ni se igualaron hardware, tiempo, implementaciones o selección de instancias. Por ello no se calcula una aceleración ni una clasificación frente a la competición. Los grafos no ejecutados permanecen sin evaluar.

En grafos dispersos, una permutación al azar rompe muchas conexiones. ACO aprovecha la adyacencia durante la construcción; los operadores globales y las claves aleatorias pueden alterar muchas conexiones simultáneamente. Esta es una explicación de diseño que debe contrastarse con más instancias y semillas, no una demostración causal.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte ../INFORME_TECNICO.md para fundamentos y ../README.md para reproducir el procedimiento.

