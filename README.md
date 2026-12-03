# Ciclos hamiltonianos con seis metaheurísticas

Proyecto de la práctica de Algoritmos Heurísticos. Implementa **GA, SA, ACO, colonia de abejas (ABC/BEE), DE y PSO**, carga el FHCP Challenge Set y conserva evidencia verificable de cada ejecución.

**Un resultado sólo es una solución cuando su costo es 0 y la ruta supera la verificación independiente.** Una búsqueda que termina sin encontrarlo no demuestra que el grafo carezca de ciclo.

## 1. Qué se entrega

- Seis algoritmos implementados en Python, sin bibliotecas externas de optimización.
- Lectura validada de archivos HCP y representación de grafos no dirigidos por conjuntos de adyacencia.
- Experimentos de varias instancias, semillas y presupuestos configurables.
- CSV con métricas; JSON con rutas, parámetros, hashes, entorno e historiales reales.
- Exportación `.tour` compatible con el formato descrito por FHCP, exclusivamente para ciclos comprobados.
- Tablas, gráficas de costo, éxito, tiempo y convergencia, con evaluación automática.
- Fundamentos, referencias y discusión en [INFORME_TECNICO.md](INFORME_TECNICO.md).
- Pruebas de regresión e integración en `tests/`.
- Evidencias originales del avance en `historico/`, separadas de los experimentos nuevos.

Las instrucciones de la práctica se usan como requisitos académicos. Este proyecto no envía archivos a terceros ni realiza inscripciones al concurso histórico.

## 2. Instalación

Se recomienda **Python 3.10 o superior**. El desarrollo y las pruebas incluidas se realizaron con Python 3.12 en Linux. Los algoritmos y el verificador sólo usan la biblioteca estándar; Matplotlib se necesita para generar gráficas.

Desde esta carpeta:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

En Windows, activa el entorno con `.venv\Scripts\activate`. Si Linux no permite crear el entorno, instala el paquete de tu distribución que proporciona `python3-venv`.

`requirements.txt` establece el intervalo de versiones admitido. `requirements-lock.txt` registra las versiones concretas del entorno con el que se generaron los reportes; para reproducirlo en una plataforma compatible se puede instalar con `python -m pip install -r requirements-lock.txt`.

## 3. Inicio rápido

### Demostración controlada

```bash
python ejecutar.py --demo --n 10 --extra 1 --semilla-grafo 1729 --corridas 5 --tiempo 0.2 --salida resultados/mi_demo.csv
python reportar.py resultados/mi_demo.csv --carpeta reporte/mi_demo --positivos-conocidos
```

El generador planta un ciclo y añade aristas aleatorias; los algoritmos reciben exclusivamente el grafo, no el ciclo oculto. Se separa la semilla del grafo de las semillas de los buscadores. La demostración es una comprobación funcional, no un sustituto del benchmark difícil.

### Una instancia real

```bash
python ejecutar.py FHCPCS/graph1.hcp --corridas 5 --tiempo 20 --salida resultados/mi_graph1.csv
python reportar.py resultados/mi_graph1.csv --carpeta reporte/mi_graph1 --fhcp
```

`--tiempo` es el presupuesto **por algoritmo, grafo y semilla**. Con seis algoritmos, cinco semillas y 20 segundos, el límite nominal de búsqueda es 600 segundos para un grafo. Se añade la carga, verificación y escritura, y las corridas exitosas terminan antes.

### Varias instancias o un directorio

```bash
python ejecutar.py FHCPCS/graph1.hcp FHCPCS/graph2.hcp FHCPCS/graph3.hcp --corridas 5 --tiempo 2 --config configuracion_ejemplo.json --salida resultados/mi_fhcp.csv
python reportar.py resultados/mi_fhcp.csv --carpeta reporte/mi_fhcp --fhcp
python ejecutar.py FHCPCS --max-grafos 10 --corridas 10 --tiempo 30 --salida resultados/primeros10.csv
```

Un directorio se recorre sin recursión, en orden natural de nombre: `graph1`, `graph2`, …, `graph10`. `--max-grafos` limita la selección; omitirlo procesa todos los archivos `.hcp` indicados. Se carga un grafo a la vez.

Para recorrer las 1,001 instancias:

```bash
python ejecutar.py FHCPCS --corridas 5 --tiempo 20 --salida resultados/conjunto_completo.csv
```

Ese comando tiene un presupuesto nominal de **600,600 segundos (166.83 horas)**, antes de sobrecostos. No se ejecutó como parte de las evidencias incluidas. Para ampliar la muestra conviene trabajar por lotes con nombres de salida diferentes.

### Seleccionar algoritmos o usar un presupuesto de evaluaciones

```bash
python ejecutar.py FHCPCS/graph1.hcp --algoritmos SA ACO --corridas 10 --semilla 100 --tiempo 30 --salida resultados/sa_aco.csv
python ejecutar.py FHCPCS/graph1.hcp --corridas 5 --tiempo 60 --max-evaluaciones 10000 --salida resultados/evaluaciones.csv
```

Las semillas son `semilla`, `semilla+1`, …, `semilla+corridas-1`. La parada ocurre al encontrar solución, agotar evaluaciones, agotar tiempo o alcanzar el límite específico de iteraciones/generaciones. Ante coincidencias se prioriza solución, después evaluaciones y después tiempo.

Una evaluación es el cálculo de costo de una candidata, completo o mediante delta. **No representa igual trabajo entre algoritmos:** un delta de SA cuesta O(1); un costo completo cuesta O(n), y decodificar claves requiere O(n log n). Por ello se reportan tanto tiempo como evaluaciones. La inicialización cuenta; la verificación final y la escritura quedan fuera del tiempo de búsqueda. Se permite completar al menos una candidata aunque el tiempo sea extremadamente pequeño. Un paso atómico puede sobrepasar el límite temporal; no es un temporizador de tiempo real.

## 4. Parámetros

Para ver todas las opciones de los programas:

```bash
python ejecutar.py --help
python reportar.py --help
python verificar.py --help
```

`configuracion_ejemplo.json` contiene **todos los parámetros específicos** de los seis algoritmos. Copia y edita ese archivo y úsalo con `--config`. Los valores efectivos, incluidos los predeterminados, quedan en el JSON de cada experimento.

| Algoritmo | Parámetros principales | Efecto |
|---|---|---|
| SA | `T0=2`, `alfa=0.999995`, `T_min=0.01` | Temperatura inicial, enfriamiento y piso positivo. |
| SA | `max_iter=10000000`, `vecindario="mixto"` | Límite de propuestas; mixto elige swap o inversión con probabilidad 1/2. `swap` reproduce el vecindario básico del avance. |
| GA | `tam_pob=100`, `p_cruza=0.9`, `p_mut=0.2` | Tamaño de población y probabilidades de cruza/mutación. |
| GA | `elite=2`, `torneo=3`, `generaciones=1000000` | Conservación de élites, presión de selección y límite. |
| ACO | `n_hormigas=20`, `alfa=1`, `beta=3` | Candidatas por ciclo y peso de feromona/heurística. |
| ACO | `rho=0.1`, `tau_min=0.01`, `tau_max=1`, `paciencia=150` | Evaporación, cotas y reinicio por ciclos sin mejora. |
| BEE | `n_fuentes=30`, `limite=100` | Fuentes y tolerancia a intentos sin mejora estricta. |
| DE | `tam_pob=60`, `F=0.5`, `CR=0.9` | Población, escala diferencial y cruza binomial. |
| PSO | `tam_enjambre=40`, `w=0.7`, `c1=c2=1.5`, `vmax=0.5` | Enjambre, inercia, componentes personal/social y límite de velocidad. |

ACO y BEE usan `max_ciclos=1000000`; DE usa `generaciones=1000000` y PSO `max_iter=1000000`. Los parámetros se validan antes de iniciar el experimento. DE requiere al menos cuatro individuos; GA exige al menos tres, `elite < tam_pob` y `torneo <= tam_pob`.

Las opciones heredadas `--T0`, `--alfa`, `--T_min`, `--max_iter` se aplican sólo a SA; `--tam_pob`, `--generaciones`, `--p_mut` sólo a GA. Si se indican, prevalecen sobre el archivo de configuración. Para cambiar DE se usa JSON, evitando aplicar accidentalmente parámetros de GA.

No incluyas `grafo`, `semilla`, `tiempo_max` ni `max_evaluaciones` dentro de la configuración por algoritmo: son controles comunes de la ejecución. No hay ajuste automático de hiperparámetros ni garantía de convergencia en un tiempo finito.

## 5. Cómo funcionan los algoritmos

Todos minimizan la misma función y conservan una permutación de `0..n-1`:

- **SA:** mantiene una ruta, propone intercambios o inversiones y acepta una degradación de costo Δ con probabilidad `exp(-Δ/T)`. Enfría lentamente hasta `T_min`. Los deltas evitan recalcular todo el costo.
- **GA:** selecciona padres por torneo, usa OX circular para conservar el orden relativo, muta intercambiando posiciones y mantiene élites. El mejor global se conserva incluso si el presupuesto termina a media generación.
- **ACO:** construye rutas siguiendo vecinos no visitados. Pondera `feromona^alfa / (1 + grado_residual)^beta`. Si queda atrapado, salta a un vértice libre; esa conexión inexistente se penaliza. Evapora y refuerza sólo aristas reales de las mejores rutas. Reinicia la feromona tras estancamiento. No aplica un solucionador externo ni reparación oculta.
- **BEE:** las obreras exploran fuentes, las observadoras seleccionan con peso `1/(1+costo)` y las exploradoras reemplazan fuentes estancadas. Usa swaps e inversiones. Toda candidata, incluidas las exploradoras, puede actualizar el mejor global.
- **DE:** trabaja con un vector real por individuo. Aplica `DE/rand/1/bin`, acota claves a `[0,1]` y acepta candidatas no peores. Los donantes pertenecen a la generación anterior.
- **PSO:** cada partícula combina inercia, mejor posición personal y mejor global compartida. La referencia social se fija al inicio de cada iteración y las velocidades se acotan. No existe un agente que dirija a los demás; `gbest` es una memoria compartida.

DE y PSO usan claves aleatorias: ordenar índices por sus claves produce una permutación. Por ejemplo, `[0.71, 0.05, 0.93, 0.30]` se decodifica como `[1, 3, 0, 2]`. Los empates se resuelven por índice, de manera determinista. En DE, el recorte puede producir empates y sesgo; se documenta como limitación.

## 6. Archivos generados e interpretación

Para `--salida resultados/ejemplo.csv` se generan:

| Archivo | Contenido |
|---|---|
| `ejemplo.csv` | Una fila por corrida. |
| `ejemplo_detalle.json` | Metadatos, hashes, parámetros, rutas en ambas bases e historiales. |
| `ejemplo_historial.json` | Historiales para las gráficas. |
| `ejemplo_tours/*.tour` | Certificados exclusivamente de corridas exitosas. |

El CSV incluye identificador, grafo, algoritmo, semilla, `n`, `m`, costo, costo/n, éxito, iteraciones, evaluaciones, tiempo, motivo de parada y ruta al certificado.

La ruta JSON `ruta_base0` usa vértices `0..n-1`; `ruta_base1` y `.tour` usan `1..n`. **El primer vértice no se repite al final**: el cierre es implícito. El arreglo siempre tiene n elementos. Un costo positivo corresponde a una candidata, nunca a un ciclo certificado.

Los historiales contienen puntos con `iteracion`, `evaluaciones`, `tiempo_s` y mejor `costo`. Guardan la primera evaluación real, cada mejora estricta y el punto final; también conservan mejoras durante la inicialización. No simulan un costo inicial igual a n. Las iteraciones incluyen la última iteración iniciada en la que se evaluó una candidata; 0 indica que sólo hubo inicialización.

Las salidas existentes no se reemplazan salvo con `--sobrescribir`. El CSV y los JSON se actualizan después de cada corrida completa; una interrupción conserva lo terminado con `completo=false`. **No se reanuda el estado interno de una corrida interrumpida.** Las escrituras de cada JSON son atómicas, pero CSV y JSON no constituyen una transacción única frente a una caída abrupta del sistema. Comprueba siempre el estado final.

## 7. Verificación independiente

Un certificado encontrado puede comprobarse así:

```bash
python verificar.py FHCPCS/graph1.hcp ruta/al/certificado.tour
```

Para comprobar rutas y métricas almacenadas en un JSON, incluidas candidatas que no alcanzaron costo cero:

```bash
python verificar.py FHCPCS/graph1.hcp resultados/fhcp_detalle.json --permitir-candidatas
python verificar.py FHCPCS/graph1.hcp resultados/fhcp_detalle.json --algoritmo ACO --semilla 0
```

La selección JSON verifica el hash del grafo. El primer comando acepta candidatas sólo si la permutación, el costo, la bandera de éxito y las dos numeraciones son consistentes. Sin `--permitir-candidatas`, una candidata incompleta produce código de salida 1. Un error de argumentos/formato produce código 2; una verificación satisfactoria devuelve 0.

## 8. Reportes y métricas

`reportar.py` produce `tabla_resumen.csv`, `tabla_resumen.md`, `evaluacion.md` y, por grafo, `costos_*.png`, `tiempo_exito_*.png` y `convergencia_*.png`.

Incluye costo mínimo, media, mediana, desviación muestral, costo/n, tiempo medio, tiempo condicionado al éxito, evaluaciones y tasa de éxito con intervalo Wilson de 95 %. Una corrida sin éxitos no tiene un tiempo al éxito: se muestra `N/D`.

La convergencia se compara por **segundos** y **evaluaciones**; no se mezclan swaps de SA con generaciones como si fueran equivalentes. Para promediar curvas de distinta duración se mantiene el último mejor costo después de terminar cada corrida. Esto conserva el resultado conocido y no representa búsqueda adicional.

`--fhcp` declara que los CSV corresponden al conjunto oficial y añade el contraste histórico y métricas de casos positivos. `--positivos-conocidos` sirve para grafos sintéticos cuyo ciclo fue plantado. No uses estas opciones para grafos cuya hamiltonicidad desconozcas.

En ese escenario, TP = corridas con certificado y FN = corridas sin certificado, como medida operativa de detección bajo presupuesto. FP = TN = 0 porque todas las instancias son positivas y los certificados se verifican. Precisión es 1 si hubo algún éxito, o N/D si no hubo predicciones positivas; recall coincide con tasa de éxito y `F1=2TP/(2TP+FN)`. **Esto no es un clasificador capaz de demostrar que un grafo es negativo.** No se informa especificidad ni se infiere una tasa de falsos positivos poblacional.

Las entradas duplicadas con el mismo identificador se rechazan para evitar contar dos veces una corrida. El histórico anterior puede resumirse, pero sus historiales carecen de tiempo/evaluaciones reales y no se grafican como si los tuvieran.

## 9. Experimentos incluidos

Los resultados nuevos se mantienen separados:

- [Demostración sintética](reporte/demo/evaluacion.md): un grafo de 10 vértices, cinco semillas por algoritmo y hasta 0.2 s por corrida.
- [Benchmark FHCP](reporte/fhcp/evaluacion.md): `graph1`, `graph2` y `graph3`; cinco semillas por algoritmo y hasta 2 s por corrida. Son **90 corridas** y **3 de las 1,001 instancias**; no es una evaluación exhaustiva del conjunto.
- [Informe técnico](INFORME_TECNICO.md): teoría, decisiones, complejidad, contraste oficial y discusión.
- [Verificación](VALIDACION.md): pruebas y revisión de las evidencias guardadas.

Los comandos exactos de esas corridas están dentro de los archivos `_detalle.json`. Los parámetros del benchmark proceden de `configuracion_ejemplo.json`. Para repetirlos elige otro nombre de salida o solicita explícitamente `--sobrescribir`.

Un presupuesto de tiempo puede dar diferente número de evaluaciones y distinto resultado según la carga y el equipo. Para reproducibilidad de las decisiones aleatorias usa semilla fija y límite de evaluaciones con tiempo suficientemente amplio; consulta los hashes antes de comparar versiones.

## 10. Estructura y costos computacionales

```text
avance1/
├── README.md                      Guía completa
├── INFORME_TECNICO.md              Fundamentos y análisis académico
├── VALIDACION.md                   Evidencia de comprobación
├── grafo.py / aptitud.py           Dominio, costo y verificación
├── codificacion.py / control.py    Claves y control experimental
├── recocido.py / genetico.py       SA y GA
├── aco.py / abejas.py              ACO y ABC discreto
├── diferencial.py / pso.py         DE y PSO con claves
├── ejecutar.py / verificar.py      Ejecución y comprobación
├── reportar.py                     Tablas, gráficos y evaluación
├── configuracion_ejemplo.json      Parámetros de los seis algoritmos
├── requirements*.txt / tests/      Instalación y regresiones
├── FHCPCS/                        1,001 instancias suministradas
├── resultados/                    CSV, JSON y TOUR nuevos
├── reporte/                       Evaluaciones y gráficos nuevos
└── historico/                     Resultados originales del avance
```

Los conjuntos de adyacencia ocupan O(n+m), con consulta promedio O(1). Evaluar una ruta cuesta O(n); verificar una permutación ocupa O(n) adicional. Las poblaciones ocupan O(Pn), donde P es su tamaño. GA y BEE hacen evaluaciones O(n); DE y PSO añaden ordenación O(n log n). ACO mantiene feromona O(m), y cada construcción recorre vértices y adyacencias, con trabajo O(n+m) en esta implementación. Ningún método evita la dificultad combinatoria general del problema.

## 11. Qué se corrigió respecto al avance

Se corrigieron la pérdida de mejores exploradoras en ABC, las rutas fuera de rango en el verificador, los fallos con límites cero y los historiales iniciales artificiales. Se añadió control de presupuesto por candidata, medición desde la inicialización, exportación de rutas, lectura estricta HCP y trazabilidad experimental. OX se implementa con llenado circular; DE es generacional y PSO actualiza sincrónicamente su referencia social. SA añade el vecindario mixto configurable, conservando la opción de swaps.

Por estas diferencias y los presupuestos nuevos, **las métricas nuevas no son una repetición controlada de los CSV antiguos**. El respaldo del código original se entrega en el paquete para consultar el estado previo.

## 12. Fuentes y atribución

El dataset fue suministrado con el avance. Se conserva su atribución al [FHCP Challenge Set de Flinders University](https://sites.flinders.edu.au/flinders-hamiltonian-cycle-project/fhcp-challenge-set/). Su página solicita citar: Haythorpe, M. (2018), *FHCP Challenge Set: The first set of structurally difficult instances of the Hamiltonian cycle problem*, Bulletin of the ICA, 83, 98–107.

Las referencias primarias de los algoritmos y las precisiones sobre el benchmarking están desarrolladas en [INFORME_TECNICO.md](INFORME_TECNICO.md). No se atribuye una licencia nueva a los datos ni a archivos de terceros.
