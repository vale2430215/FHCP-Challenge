# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph46.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 2 | 3.8 | 4.0 | 1.317 | 0.01152 | 20.0011 | N/D | 6316 |
| graph46.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 276 | 282 | 281.0 | 3.859 | 0.85455 | 20.0001 | N/D | 84814 |
| graph46.hcp | DE | 10 | 0.0 | 0.0–27.8 | 309 | 310.5 | 310.5 | 1.354 | 0.94091 | 20.0005 | N/D | 30945 |
| graph46.hcp | GA | 10 | 0.0 | 0.0–27.8 | 137 | 150.1 | 151.0 | 6.437 | 0.45485 | 20.0001 | N/D | 60142 |
| graph46.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 295 | 303 | 303.5 | 3.399 | 0.91818 | 20.0003 | N/D | 27086 |
| graph46.hcp | SA | 10 | 0.0 | 0.0–27.8 | 16 | 22.4 | 24.0 | 4.142 | 0.06788 | 20.0 | N/D | 981843 |
| graph47.hcp | ACO | 10 | 20.0 | 5.7–51.0 | 0 | 2.1 | 2.0 | 1.524 | 0.00629 | 19.38 | 16.8948 | 7083 |
| graph47.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 271 | 285.5 | 287.5 | 8.797 | 0.85479 | 20.0005 | N/D | 95228 |
| graph47.hcp | DE | 10 | 0.0 | 0.0–27.8 | 308 | 312.2 | 313.0 | 1.989 | 0.93473 | 20.0004 | N/D | 34762 |
| graph47.hcp | GA | 10 | 0.0 | 0.0–27.8 | 143 | 149.4 | 150.0 | 4.115 | 0.44731 | 20.0012 | N/D | 63841 |
| graph47.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 303 | 306.8 | 306.5 | 3.259 | 0.91856 | 20.0004 | N/D | 23836 |
| graph47.hcp | SA | 10 | 0.0 | 0.0–27.8 | 17 | 23 | 22.0 | 3.771 | 0.06886 | 20.0 | N/D | 948218 |
| graph48.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 8 | 9 | 9.0 | 0.816 | 0.02663 | 20.0011 | N/D | 6444 |
| graph48.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 262 | 271.8 | 271.5 | 5.35 | 0.80414 | 20.0003 | N/D | 86872 |
| graph48.hcp | DE | 10 | 0.0 | 0.0–27.8 | 310 | 315.1 | 316.0 | 2.726 | 0.93225 | 20.0003 | N/D | 36568 |
| graph48.hcp | GA | 10 | 0.0 | 0.0–27.8 | 141 | 151.6 | 151.0 | 6.204 | 0.44852 | 20.0013 | N/D | 56678 |
| graph48.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 302 | 306.5 | 307.0 | 1.958 | 0.9068 | 20.0003 | N/D | 25429 |
| graph48.hcp | SA | 10 | 0.0 | 0.0–27.8 | 21 | 26.1 | 25.5 | 4.701 | 0.07722 | 20.0 | N/D | 887171 |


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

