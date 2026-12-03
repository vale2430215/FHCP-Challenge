# Evaluación experimental



Resultados calculados a partir de las corridas guardadas. No se imputan éxitos.



| Grafo | Algoritmo | Corridas | Éxito % | IC Wilson 95 % | Costo mín | Costo medio | Mediana | Desv. muestral | Costo/n | Tiempo medio s | Tiempo al éxito s | Evaluaciones medias |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sintetico_10 | ACO | 5 | 100.0 | 56.6–100.0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.0002 | 0.0002 | 4 |
| sintetico_10 | BEE | 5 | 100.0 | 56.6–100.0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.0041 | 0.0041 | 747 |
| sintetico_10 | DE | 5 | 100.0 | 56.6–100.0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.0244 | 0.0244 | 2082 |
| sintetico_10 | GA | 5 | 100.0 | 56.6–100.0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.0133 | 0.0133 | 1051 |
| sintetico_10 | PSO | 5 | 40.0 | 11.8–76.9 | 0 | 0.8 | 1 | 0.837 | 0.08 | 0.1211 | 0.0026 | 13763 |
| sintetico_10 | SA | 5 | 100.0 | 56.6–100.0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.0175 | 0.0175 | 3917 |


La desviación es muestral (N/D con una corrida). El intervalo Wilson resume la incertidumbre entre semillas de cada grafo; no garantiza independencia entre grafos.

El tiempo al éxito sólo promedia corridas exitosas; N/D significa que no hubo ninguna. El tiempo medio de búsqueda incluye inicialización y termina al hallar costo cero o agotar un límite.

Las evaluaciones completas O(n) y las delta O(1) no equivalen a igual trabajo; el panel de tiempo es la comparación principal. En SA mixto, aplicar una inversión cuesta O(n) aunque su delta sea O(1).

Las curvas usan el primer costo medido y cada mejora real. Para promediar, mantienen constante el último mejor costo tras terminar una corrida; no suponen que continuó buscando.



## Cobertura y comportamiento observado



| Algoritmo | Grafos probados | Resueltos ≥1 vez | Cobertura del subconjunto | Corridas exitosas | Corridas |
|---|---|---|---|---|---|
| ACO | 1 | 1 | 100.00% | 5 | 5 |
| BEE | 1 | 1 | 100.00% | 5 | 5 |
| DE | 1 | 1 | 100.00% | 5 | 5 |
| GA | 1 | 1 | 100.00% | 5 | 5 |
| PSO | 1 | 1 | 100.00% | 2 | 5 |
| SA | 1 | 1 | 100.00% | 5 | 5 |


En esta muestra, el primer algoritmo por tasa de éxito y, en empate, menor costo relativo medio es **BEE**. Este orden describe estas corridas, no superioridad general ni significancia estadística. Si se mezclan presupuestos distintos, el orden deja de ser una comparación controlada.



Motivos de parada: solucion=27, tiempo=3.



## Precisión, recall y F1 en casos positivos conocidos



Una predicción positiva significa entregar un certificado válido; un fallo de búsqueda cuenta como FN operativo, sin afirmar que el grafo sea no hamiltoniano. TP=éxitos, FN=fallos, FP=TN=0. Precisión=TP/(TP+FP), recall=TP/(TP+FN), F1=2TP/(2TP+FP+FN). Precisión es N/D si no hubo predicciones positivas; F1 es 0 cuando TP=0 y FN>0.



| Algoritmo | TP | FP | FN | TN | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|---|
| ACO | 5 | 0 | 0 | 0 | 1.0 | 1.0 | 1.0 |
| BEE | 5 | 0 | 0 | 0 | 1.0 | 1.0 | 1.0 |
| DE | 5 | 0 | 0 | 0 | 1.0 | 1.0 | 1.0 |
| GA | 5 | 0 | 0 | 0 | 1.0 | 1.0 | 1.0 |
| PSO | 2 | 0 | 3 | 0 | 1.0 | 0.4 | 0.5714285714285714 |
| SA | 5 | 0 | 0 | 0 | 1.0 | 1.0 | 1.0 |


Estas métricas no evalúan clasificación de grafos negativos: no hay especificidad ni evidencia para estimar falsos positivos frente a una población mixta. La precisión igual a 1 deriva de verificar certificados y no demuestra que el buscador encuentre todos los ciclos.



## Evidencias



Los CSV contienen métricas; los archivos *_detalle.json conservan rutas, parámetros efectivos, hashes de entrada/código, entorno, semillas y estado completo/interrumpido. Los .tour sólo se emiten cuando el verificador confirma un ciclo. Consulte el [informe técnico](../../INFORME_TECNICO.md) para fundamentos y el [README](../../README.md) para reproducir el procedimiento.

