# Informe técnico: búsqueda de ciclos hamiltonianos

## 1. Objetivo y alcance

Se completa el avance de la práctica mediante seis implementaciones propias: algoritmo genético de control (GA), recocido simulado (SA), colonia de hormigas (ACO), colonia artificial de abejas discreta (ABC/BEE), evolución diferencial (DE) e inteligencia de partículas (PSO). Se entrega código ejecutable, documentación, rutas auditables y evaluación experimental con tablas y gráficos.

El criterio de éxito es encontrar un certificado completo verificable, no simplemente reducir el costo. La muestra FHCP incluida es pequeña y su presupuesto breve: permite evaluar funcionamiento y comportamiento inicial, pero no establecer un ganador universal. Las tablas numéricas y las conclusiones condicionadas a esas corridas se generan en [reporte/fhcp/evaluacion.md](reporte/fhcp/evaluacion.md); las pruebas sintéticas se presentan separadas en [reporte/demo/evaluacion.md](reporte/demo/evaluacion.md).

## 2. Fundamentación del problema

Sea G=(V,E) un grafo simple no dirigido, con V={0,…,n−1}. Cada vértice representa una posición que debe visitarse y cada arista una conexión permitida. Un camino simple es una secuencia de vértices distintos donde cada par consecutivo pertenece a E. Su longitud es su número de aristas. Un ciclo simple añade la conexión del último vértice al primero. Un ciclo hamiltoniano incluye exactamente todos los vértices: tiene n vértices distintos y n aristas, contando el cierre.

La representación `[v0,…,v(n−1)]` omite el v0 repetido al final; la verificación comprueba ese cierre de manera explícita. Un camino hamiltoniano no cerrado no basta.

La versión de decisión del HCP es NP-completa [1]. Encontrar un certificado general es computacionalmente difícil; ello no significa que toda instancia exija tiempo exponencial. Para un grafo no dirigido, fijando el origen y descartando el sentido inverso quedan (n−1)!/2 órdenes potenciales. Las metaheurísticas recorren sólo una parte de ese espacio. Su fracaso bajo un límite de tiempo no certifica inexistencia.

El TSP incorpora costos de viaje y busca minimizar su suma. HCP pregunta por la existencia de un ciclo usando sólo aristas permitidas. Puede transformarse en una optimización sobre órdenes asignando penalización 0 a conexiones presentes y 1 a ausentes, como hace este proyecto. No se usan distancias euclidianas ni se supone desigualdad triangular.

## 3. Representación y función de evaluación

Una candidata es una permutación π de V. Los operadores de intercambio, inversión y OX mantienen todos los vértices una sola vez. DE y PSO usan un vector real x y decodifican sus índices por orden ascendente de claves; esta idea de claves aleatorias permite conectar operaciones continuas con órdenes discretos [2]. Los empates se resuelven de forma estable por índice.

La función común es:

```text
C(π) = suma, para i=0..n−1, de 1 si {π[i], π[(i+1) mod n]} no pertenece a E; 0 si pertenece.
```

Su rango es 0..n. Para una permutación válida, C(π)=0 si y sólo si π describe un ciclo hamiltoniano. Una buena permutación con costo positivo sigue siendo una candidata incompleta respecto a las conexiones.

La verificación independiente comprueba longitud n, enteros dentro de 0..n−1, ausencia de repetidos y costo cero. No confía exclusivamente en el número que retorna el algoritmo. El costo/n facilita expresar la fracción de conexiones rotas al comparar tamaños diferentes, pero no convierte un costo positivo en éxito.

La adyacencia se almacena en conjuntos: O(n+m) memoria, consulta promedio O(1) y evaluación O(n). SA calcula deltas exactos de swaps o inversiones en O(1); aplicar una inversión todavía mueve O(n) elementos en el peor caso. Para DE y PSO, ordenar claves cuesta O(n log n).

## 4. Algoritmos y decisiones de diseño

### 4.1 GA de control

La población contiene permutaciones aleatorias. La selección por torneo prioriza bajo costo; OX copia un segmento y completa posiciones circularmente con el orden relativo del segundo padre. La mutación intercambia dos posiciones. El elitismo conserva las mejores rutas y un archivo global evita perder mejoras si la corrida termina a media generación. Es una base de control sencilla, sin búsqueda local adicional ni operador externo.

### 4.2 Recocido simulado

SA parte de una ruta y compara propuestas vecinas. Si Δ≤0 acepta; en otro caso acepta con probabilidad exp(−Δ/T). La temperatura sigue T←max(alfa·T,T_min). El mecanismo permite aceptar degradaciones y escapar de mínimos locales, de acuerdo con el planteamiento de Kirkpatrick y colaboradores [3].

El modo `swap` realiza exclusivamente los intercambios pedidos por la práctica. El modo `mixto`, usado en las evidencias nuevas, elige con igual probabilidad swap o inversión de un tramo; ambas operaciones conservan la permutación. La temperatura no llega a cero. Un enfriamiento lento puede conservar demasiada exploración en corridas de apenas dos segundos; debe ajustarse con una muestra de calibración separada si se busca rendimiento competitivo.

### 4.3 Colonia de hormigas

Cada hormiga construye una permutación desde un vértice aleatorio. Elige entre vecinos libres con peso `tau(u,v)^alfa * (1/(1+grado_residual(v)))^beta`. Favorecer bajo grado residual intenta anticipar cuellos de botella. Si no hay vecino libre, salta a otro vértice sin visitar; la arista inexistente se penaliza y no recibe feromona.

La feromona se evapora con rho, se acota entre tau_min y tau_max y se refuerza con las mejores rutas del ciclo y global. Tras paciencia ciclos sin mejora, se reinicia. Es una adaptación educativa de ACO con cotas MAX-MIN [4], no una reproducción exacta de todos los detalles de una variante publicada. La búsqueda utiliza la estructura del grafo al construir; aun así, visitar todos los vértices puede dejar un cierre imposible. No se confunde esa ruta con una solución.

### 4.4 Colonia artificial de abejas

Cada fuente es una permutación. Las obreras proponen swaps o inversiones; las observadoras seleccionan fuentes con peso `1/(1+C)` y repiten búsqueda vecinal. Las exploradoras reemplazan fuentes que exceden el límite de intentos sin mejora estricta. La adaptación conserva las fases del modelo ABC [5], sustituyendo las operaciones continuas por operadores de permutación.

Toda candidata evaluada actualiza el mejor global si corresponde. Esto incluye explícitamente las fuentes nuevas de exploradoras, corrigiendo el error detectado en el avance. Los empates pueden aceptarse para recorrer mesetas, pero aumentan el contador de estancamiento.

### 4.5 Evolución diferencial

Cada individuo contiene n claves reales. Se aplica `DE/rand/1/bin`: el mutante `xa + F*(xb−xc)` usa tres donantes distintos y ajenos al individuo objetivo. La cruza binomial garantiza al menos una componente mutante. Las claves se recortan a [0,1] y se decodifican. Una candidata sustituye al objetivo si su costo no es peor [6].

Los donantes se toman de la generación anterior. El recorte puede generar empates; el criterio estable de índices introduce un sesgo que debe reconocerse. Un pequeño cambio continuo puede alterar varias posiciones discretas, por lo que la proximidad de claves no equivale necesariamente a similitud de aristas.

### 4.6 Inteligencia de partículas

Cada partícula conserva posición, velocidad y mejor posición personal. Su actualización combina inercia y atracciones hacia la memoria personal y la mejor posición global [7]. Se acota la velocidad para moderar cambios. El referente social se toma al inicio de cada iteración, sincrónicamente; el mejor global es memoria compartida, no una partícula con facultades de mando.

Las posiciones se decodifican por claves. Al converger en posiciones reales, el enjambre puede fijar un orden que todavía contiene conexiones inválidas: convergencia numérica no implica ciclo hamiltoniano. No se añadieron reinicios o reparaciones ocultas que alterasen esa interpretación.

## 5. Dataset, formatos y comparación oficial

La fuente oficial [8] declara 1,001 grafos hamiltonianos, entre 66 y 9,528 vértices. La página publica el formato HCP con cabecera, dimensión y lista de aristas numeradas desde 1. Este proyecto convierte a base 0 al cargar y valida tipo, formato, terminador, rangos y ausencia de lazos. Los certificados se exportan con TOUR_SECTION y numeración 1..n, sin repetir el origen.

El ganador histórico, Nathann Cohen y David Coudert, entregó ciclos de 985 grafos: 98.40 % del conjunto [8]. Ese resultado cuenta instancias distintas. Aquí el criterio comparable es cuántos grafos se resolvieron al menos una vez; también se informa éxito por corrida, que es una métrica diferente. La competición ya concluyó; no se realiza ninguna entrega oficial.

La comparación usa como referencia de calidad el costo óptimo conocido 0. Un resultado de costo 1 tiene una conexión faltante y una brecha absoluta de 1; no equivale a resolver el grafo ni admite un porcentaje de error relativo respecto a un óptimo cero.

No se dispone de ejecuciones locales del equipo ganador con los mismos recursos. Por tanto, la referencia histórica contextualiza la distancia respecto al objetivo, pero no permite afirmar aceleración, equivalencia o posición competitiva. Tampoco se extrapola el rendimiento de tres instancias pequeñas a las restantes 998.

## 6. Protocolo experimental

Se ejecutan cinco semillas (0..4) para cada combinación de algoritmo e instancia. El benchmark usa `graph1.hcp`, `graph2.hcp` y `graph3.hcp`, de 66, 70 y 78 vértices respectivamente, un máximo de 2 segundos por corrida y la configuración entregada. Son 90 corridas, con 180 segundos nominales de búsqueda. La selección por los tres primeros nombres es determinista y cómoda, pero no aleatoria ni representativa del espectro de tamaños.

La demostración usa un grafo sintético de 10 vértices y 16 aristas, semilla del grafo 1729, cinco corridas por algoritmo y hasta 0.2 segundos cada una. Se mantiene separada para no inflar los indicadores del FHCP con instancias más fáciles.

Los experimentos se ejecutan secuencialmente por algoritmo e instancia; las poblaciones iniciales consumen presupuesto. La comprobación de tiempo se hace entre candidatas, de modo que una operación atómica puede rebasar el límite. La escritura, carga y verificación final no se incluyen en el tiempo de búsqueda. Se garantiza una primera candidata aun con un presupuesto mínimo. Estos detalles se documentan para no presentar el límite como una garantía de tiempo real.

Se registran semillas, parámetros efectivos, hashes SHA-256 de grafos y código, fecha con zona America/Mexico_City, versión de Python y plataforma. No hay certificación de exclusividad de CPU ni control de frecuencia; la carga del sistema y la instrumentación influyen en el número de propuestas por segundo. Para reproducir decisiones aleatorias se usa un presupuesto de evaluaciones y un límite temporal no restrictivo.

Cada algoritmo conserva el mejor global, por lo que el costo del historial no aumenta. Se registran primera evaluación real, mejoras y final. Los gráficos comparan tiempo y evaluaciones; no superponen generaciones, ciclos y swaps bajo una misma unidad ficticia.

## 7. Métricas y lectura estadística

Se informa tasa de éxito, cobertura de grafos distintos, costo mínimo, media, mediana, desviación muestral, costo normalizado, tiempo medio, tiempo condicionado al éxito y evaluaciones. El intervalo Wilson de 95 % se calcula por combinación grafo/algoritmo. Con cinco semillas su incertidumbre es amplia; un 0 % observado no demuestra probabilidad real de éxito nula.

El tiempo al éxito sólo existe para corridas exitosas: los fallos no se cuentan como éxitos a los dos segundos. Todas las corridas conservan su duración y motivo de parada. Las evaluaciones completas y delta tienen distinto costo; por eso no se trata a un mismo número de evaluaciones como un presupuesto computacional idéntico.

La práctica menciona precisión, recall y F1. En estas instancias positivas conocidas puede hacerse una interpretación operativa: TP es emitir un certificado válido y FN es no emitirlo bajo presupuesto. Entonces recall=TP/(TP+FN), precisión=TP/(TP+FP) y F1=2TP/(2TP+FP+FN). Como no hay casos negativos y se verifican certificados, FP=TN=0; precisión es 1 cuando TP>0 e indefinida cuando TP=0. F1 vale 0 si TP=0 y FN>0.

Este cálculo no evalúa un clasificador general. Un timeout no afirma inexistencia de ciclo y no hay evidencia para especificidad ni comportamiento ante una población mixta de grafos. La tasa de éxito y la cobertura siguen siendo las métricas principales para la tarea de búsqueda.

## 8. Discusión y conclusiones

En la muestra FHCP, **ACO obtuvo 3 éxitos en 15 corridas (20 %)**: resolvió `graph2` con las semillas 0, 2 y 3, equivalentes a 3/5 éxitos en esa instancia (60 %). El tiempo medio condicionado al éxito en `graph2` fue aproximadamente 1.091 s. Su cobertura del subconjunto fue 1 de 3 grafos (33.33 %). En `graph1` y `graph3`, las diez corridas de ACO terminaron con costo 1: el cierre completo sigue sin certificarse.

SA, GA, BEE, DE y PSO no obtuvieron certificados en sus respectivas 15 corridas FHCP. Por tasa de éxito y costos observados, ACO fue el método que mejor se adaptó a esta muestra y presupuesto. No hay evidencia para afirmar que sea superior en las instancias grandes o con otros hiperparámetros.

La demostración sintética obtuvo 27 éxitos en 30 corridas: SA, GA, ACO, BEE y DE alcanzaron 5/5; PSO alcanzó 2/5. Esto acredita que los seis pueden producir certificados en un ejemplo pequeño y muestra que incluso allí algunas semillas de PSO se estancan.

Las cifras completas, el ranking descriptivo y los motivos de parada se presentan en los reportes enlazados al principio. Si ningún algoritmo resuelve una instancia, la comparación por costo describe acercamiento al objetivo, no victoria por éxito. La hipótesis de que ACO se beneficia de construir por adyacencia es coherente con su diseño, pero requiere más instancias y repeticiones para una conclusión general.

Los cuellos de botella son la dispersión del grafo, la necesidad de conservar subrutas útiles y el cierre global. Los intercambios y las claves pueden romper varias conexiones; las construcciones locales pueden quedar atrapadas o terminar sin cierre. Los operadores de inversión conservan las conexiones internas de un tramo en grafos no dirigidos y modifican sus fronteras, una ventaja estructural potencial cuyo efecto depende de la temperatura y la instancia.

El proyecto cumple el ciclo completo de cargar, buscar, conservar una candidata, verificar, exportar evidencia y comparar. La corrección de sus certificados puede comprobarse independientemente; su capacidad de encontrar certificados sigue siendo heurística. Resolver el conjunto completo o superar el resultado histórico no es una afirmación de esta entrega.

Como ampliación experimental se recomienda separar calibración y evaluación, muestrear estratos de tamaño y grado, aumentar semillas, explorar sensibilidad de temperatura/feromona y comparar con métodos especializados bajo condiciones equivalentes. No se entrenaron parámetros sobre las tres instancias y después se presentó el mismo conjunto como evaluación independiente.

### Evidencia gráfica de la muestra

![Éxito y tiempo por algoritmo en graph2](reporte/fhcp/tiempo_exito_graph2_hcp.png)

Figura 1. Sólo ACO alcanzó ciclos en graph2 bajo el presupuesto de dos segundos. La barra temporal promedia todas las corridas, incluidas las fallidas; el tiempo condicionado al éxito se informa por separado en las tablas.

![Convergencia por tiempo y evaluaciones en graph2](reporte/fhcp/convergencia_graph2_hcp.png)

Figura 2. Las curvas muestran mejor costo medio sobre cinco semillas. El panel por evaluaciones no debe interpretarse como igualdad de trabajo entre métodos. Un promedio de 0.4 en ACO combina tres éxitos de costo 0 y dos fallos de costo 1.

![Costos finales en graph1](reporte/fhcp/costos_graph1_hcp.png)

Figura 3. ACO terminó con costo 1 en las cinco corridas de graph1: cercano al objetivo, pero sin un certificado completo.

![Costos finales en graph3](reporte/fhcp/costos_graph3_hcp.png)

Figura 4. Los costos de graph3 confirman la ventaja descriptiva de construir por adyacencia en esta muestra y la persistencia del obstáculo final. Las demás gráficas y tablas se incluyen en `reporte/`.

## 9. Correspondencia con los entregables

| Requisito de la práctica | Evidencia |
|---|---|
| Fundamentos de grafos, caminos y ciclos | Secciones 2 y 3 de este informe. |
| Representación legal y fitness | `aptitud.py`, `codificacion.py`, pruebas de operadores y sección 3. |
| GA, SA, ACO, Bee Colony, DE y PSO propios | Seis módulos y sección 4. |
| Carga FHCP y retorno de arreglos | `grafo.py`, funciones de algoritmo y `_detalle.json`. |
| Tablas y gráficos de éxito y tiempo | `reportar.py` y `reporte/fhcp/`. |
| Precisión, recall y F1, con sus límites | Sección 7 y `metricas_positivos.json`. |
| Contraste con FHCP y conclusiones | Secciones 5 y 8; evaluación experimental. |
| Instrucciones completas | `README.md`. |

## 10. Referencias primarias

Consultadas el 11 de noviembre de 2026. Se parafrasean los mecanismos; no se reproducen artículos completos.

1. Karp, R. M. (1972). *Reducibility among Combinatorial Problems*. En Complexity of Computer Computations, pp. 85–103. [DOI](https://doi.org/10.1007/978-1-4684-2001-2_9). [Texto del artículo](https://cgi.di.uoa.gr/~sgk/teaching/grad/handouts/karp.pdf).
2. Bean, J. C. (1994). *Genetic Algorithms and Random Keys for Sequencing and Optimization*. ORSA Journal on Computing, 6(2), 154–160. [DOI y editorial](https://pubsonline.informs.org/doi/10.1287/ijoc.6.2.154).
3. Kirkpatrick, S., Gelatt, C. D. y Vecchi, M. P. (1983). *Optimization by Simulated Annealing*. Science, 220, 671–680. [DOI](https://doi.org/10.1126/science.220.4598.671).
4. Dorigo, M. (2007). *Ant colony optimization*. Scholarpedia, 2(3), 1461. Artículo del autor de ACO. [Artículo](https://www.scholarpedia.org/article/Ant_colony_optimization).
5. Karaboga, D. (2010). *Artificial bee colony algorithm*. Scholarpedia, 5(3), 6915. Artículo del creador de ABC. [Artículo](https://www.scholarpedia.org/article/Artificial_bee_colony_algorithm).
6. Storn, R. y Price, K. (1997). *Differential Evolution – A Simple and Efficient Heuristic for Global Optimization over Continuous Spaces*. Journal of Global Optimization, 11, 341–359. [DOI](https://doi.org/10.1023/A:1008202821328).
7. Kennedy, J. y Eberhart, R. (1995). *Particle swarm optimization*. Proceedings of ICNN’95, 4, 1942–1948. [DOI](https://doi.org/10.1109/ICNN.1995.488968). [Texto del artículo](https://staff.washington.edu/paymana/swarm/kennedy95-ijcnn.pdf).
8. Flinders University. *FHCP Challenge Set*: descripción, resultados y formatos. [Página oficial](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/). Referencia solicitada por el proyecto: Haythorpe, M. (2018), *FHCP Challenge Set: The first set of structurally difficult instances of the Hamiltonian cycle problem*, Bulletin of the ICA, 83, 98–107.
