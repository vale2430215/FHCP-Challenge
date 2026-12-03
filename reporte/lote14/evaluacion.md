# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| graph43.hcp | ACO | 10 | 20.0 | 5.7–51.0 | 0 | 1.9 | 2.0 | 1.449 | 0.00613 | 18.6661 | 13.326 | 8219 |
| graph43.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 242 | 257.1 | 257.5 | 6.887 | 0.82935 | 20.0001 | N/D | 118928 |
| graph43.hcp | DE | 10 | 0.0 | 0.0–27.8 | 285 | 287.8 | 287.5 | 1.989 | 0.92839 | 20.0001 | N/D | 52638 |
| graph43.hcp | GA | 10 | 0.0 | 0.0–27.8 | 104 | 114.7 | 115.5 | 7.258 | 0.37 | 20.0001 | N/D | 94748 |
| graph43.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 280 | 284.7 | 284.5 | 2.669 | 0.91839 | 20.0002 | N/D | 38387 |
| graph43.hcp | SA | 10 | 0.0 | 0.0–27.8 | 8 | 10.4 | 10.0 | 1.35 | 0.03355 | 20.0 | N/D | 1536116 |
| graph44.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.7 | 2.0 | 1.889 | 0.00849 | 20.0007 | N/D | 11608 |
| graph44.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 257 | 267.2 | 267.5 | 5.16 | 0.84025 | 20.0001 | N/D | 134937 |
| graph44.hcp | DE | 10 | 0.0 | 0.0–27.8 | 293 | 297 | 297.0 | 2.0 | 0.93396 | 20.0002 | N/D | 43969 |
| graph44.hcp | GA | 10 | 0.0 | 0.0–27.8 | 114 | 118.6 | 118.0 | 4.006 | 0.37296 | 20.0001 | N/D | 100989 |
| graph44.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 285 | 291 | 291.5 | 2.981 | 0.91509 | 20.0002 | N/D | 33852 |
| graph44.hcp | SA | 10 | 0.0 | 0.0–27.8 | 10 | 13.2 | 13.0 | 1.989 | 0.04151 | 20.0 | N/D | 1510702 |
| graph45.hcp | ACO | 10 | 0.0 | 0.0–27.8 | 1 | 2.3 | 2.0 | 1.16 | 0.0071 | 20.001 | N/D | 8947 |
| graph45.hcp | BEE | 10 | 0.0 | 0.0–27.8 | 267 | 274.8 | 275.0 | 4.917 | 0.84815 | 20.0001 | N/D | 117396 |
| graph45.hcp | DE | 10 | 0.0 | 0.0–27.8 | 301 | 302.1 | 302.0 | 1.37 | 0.93241 | 20.0002 | N/D | 54536 |
| graph45.hcp | GA | 10 | 0.0 | 0.0–27.8 | 122 | 134.6 | 136.0 | 5.929 | 0.41543 | 20.0001 | N/D | 73924 |
| graph45.hcp | PSO | 10 | 0.0 | 0.0–27.8 | 296 | 298.3 | 298.0 | 2.359 | 0.92068 | 20.0002 | N/D | 33347 |
| graph45.hcp | SA | 10 | 0.0 | 0.0–27.8 | 10 | 13.7 | 14.0 | 2.541 | 0.04228 | 20.0 | N/D | 1178794 |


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

