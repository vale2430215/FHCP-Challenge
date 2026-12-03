# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph26.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.8 | 2.0 | 0.919 | 0.00857 | 20.0006 | N/D | 16448 |
| graph26.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 140 | 147.2 | 148.5 | 3.853 | 0.70095 | 20.0001 | N/D | 242061 |
| graph26.hcp | DE | 10 | 0.0 | 0.0–27.8 | 180 | 184.7 | 184.0 | 3.401 | 0.87952 | 20.0001 | N/D | 89778 |
| graph26.hcp | GA | 10 | 0.0 | 0.0–27.8 | 56 | 61.3 | 62.0 | 2.791 | 0.2919 | 20.0001 | N/D | 144374 |
| graph26.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 180 | 184.1 | 184.0 | 2.998 | 0.87667 | 20.0001 | N/D | 66698 |
| graph26.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 4.7 | 5.0 | 1.418 | 0.02238 | 20.0 | N/D | 1512014 |
| graph27.hcp | ACO | 10 | 20.0 | 5.7–51.0 | 0 | 1.4 | 2.0 | 0.843 | 0.00654 | 18.1035 | 10.5147 | 14633 |
| graph27.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 147 | 150.1 | 149.5 | 2.234 | 0.7014 | 20.0003 | N/D | 244747 |
| graph27.hcp | DE | 10 | 0.0 | 0.0–27.8 | 187 | 191.2 | 191.0 | 2.898 | 0.89346 | 20.0001 | N/D | 91712 |
| graph27.hcp | GA | 10 | 0.0 | 0.0–27.8 | 60 | 65.9 | 66.5 | 3.414 | 0.30794 | 20.0001 | N/D | 143187 |
| graph27.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 185 | 190.8 | 191.5 | 3.425 | 0.89159 | 20.0001 | N/D | 64170 |
| graph27.hcp | SA | 10 | 0.0 | 0.0–27.8 | 3 | 3.6 | 3.5 | 0.699 | 0.01682 | 20.0 | N/D | 1660399 |
| graph28.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 1.6 | 1.0 | 0.843 | 0.00721 | 20.0005 | N/D | 15332 |
| graph28.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 154 | 160.1 | 161.0 | 3.315 | 0.72117 | 20.0 | N/D | 224175 |
| graph28.hcp | DE | 10 | 0.0 | 0.0–27.8 | 195 | 199.8 | 201.0 | 2.573 | 0.9 | 20.0002 | N/D | 74542 |
| graph28.hcp | GA | 10 | 0.0 | 0.0–27.8 | 58 | 65.8 | 66.0 | 3.736 | 0.2964 | 20.0004 | N/D | 131708 |
| graph28.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 193 | 198 | 197.5 | 4.372 | 0.89189 | 20.0001 | N/D | 55452 |
| graph28.hcp | SA | 10 | 0.0 | 0.0–27.8 | 1 | 3.5 | 3.5 | 1.509 | 0.01577 | 20.0 | N/D | 1677817 |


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

