# Validación de la entrega

Fecha de comprobación: 11 de noviembre de 2026. Entorno: Linux, Python 3.12; versiones de dependencias en `requirements-lock.txt`.

## Pruebas automatizadas

Comando ejecutado desde la raíz del proyecto:

```bash
python3 -m unittest discover -s tests -v
```

**Resultado: 10 pruebas correctas.** Se comprueban:

1. Rechazo de rutas malformadas y comprobación obligatoria del cierre.
2. Deltas de swap e inversión frente al recálculo completo: 1,800 comparaciones y conservación de la ruta original.
3. Conservación de permutaciones por OX y decodificación de claves, incluidos empates.
4. Carga HCP estricta, rechazo de formatos/rangos inválidos y exportación TOUR.
5. Invariantes de las seis metaheurísticas, límite de una evaluación y reproducibilidad con presupuesto fijo de 250 evaluaciones.
6. Regresión de ABC: una exploradora mejora de costo 7 a 6 y el resultado conserva esa mejora.
7. Parámetros inválidos: presupuestos cero, temperaturas incorrectas, poblaciones insuficientes y otros límites.
8. Interrupción por tiempo bajo un presupuesto pequeño.
9. Integración CLI: resultados JSON, certificados, protección de salidas existentes y verificador externo con rutas válidas/incorrectas.
10. Cálculo de métricas, intervalo Wilson y promedio de convergencia.

Las pruebas temporales no alteran los resultados entregados. La suite usa sólo la biblioteca estándar; generar gráficas requiere Matplotlib.

## Inspección del dataset

Se cargaron secuencialmente los **1,001 archivos HCP** con el lector definitivo, sin errores. Dimensión mínima: 66; máxima: 9,528. Evidencia: [resultados/inspeccion_dataset.json](resultados/inspeccion_dataset.json).

La inspección comprueba el formato y la construcción del grafo. No ejecuta búsquedas ni pretende certificar ciclos para todas las instancias.

## Auditoría de experimentos

Se reabrieron los JSON y los certificados después de las búsquedas. Para cada corrida se comprobó:

- Estado final `completo=true`.
- Hash del archivo de grafo cuando procede y hashes de los módulos Python de la entrega.
- Permutación legal y correspondencia exacta entre las numeraciones base 0 y base 1.
- Costo recalculado igual al costo guardado; éxito igual a verificación independiente.
- Historial de mejor costo no creciente y punto final consistente.
- Cada TOUR coincide con su ruta JSON y constituye un ciclo hamiltoniano.

| Experimento | Corridas auditadas | Certificados verificados |
|---|---:|---:|
| Sintético | 30 | 27 |
| Subconjunto FHCP | 90 | 3 |
| Total | 120 | 30 |

Evidencia resumida: [resultados/auditoria.json](resultados/auditoria.json).

También se verificó el conjunto de 30 candidatas por cada grafo FHCP mediante `verificar.py --permitir-candidatas` y los tres certificados de graph2 mediante su lectura TOUR. Las candidatas de costo positivo conservan su etiqueta de fallo.

## Reportes

Se generaron tablas y **12 imágenes**: tres por cada uno de los cuatro grafos (un sintético y tres FHCP). Se revisaron visualmente los gráficos de costo, éxito/tiempo y convergencia. Los reportes no mezclan los resultados sintéticos con el benchmark real.

## Límites de la validación

Las pruebas y las 120 corridas comprueban el comportamiento descrito y la consistencia de la evidencia. No constituyen una demostración formal de ausencia de cualquier error ni una evaluación exhaustiva del rendimiento. Sólo tres grafos del FHCP se sometieron a búsqueda en esta entrega; los restantes 998 permanecen sin evaluar por los algoritmos.
