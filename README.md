# Equipo 1 · Análisis de Algoritmos

Proyecto integrador de la EE **Análisis de Algoritmos**, Licenciatura en Ingeniería de Software, Universidad Veracruzana, Facultad de Contaduría y Administración, región Coatzacoalcos-Minatitlán. Docente Ángel Yram González Bartolo.

## Integrantes

| Nombre | Matrícula |
| --- | --- |
| BELTRAN SANTOS RAFAEL ALEJANDRO | S23017374 |
| FRANCO TOLEDO YAEL | S23017346 |
| GUTIERREZ SANTIAGO JESICA MARISSA | S23017365 |
| LEON CRUZ JOSE EMILIO | S23017360 |
| SANCHEZ SAUCEDO RENE EMILIANO | S23017381 |

## Descripción del proyecto

El programa registra, ordena y busca matrículas desde la consola. En la entrega final compara seis algoritmos de ordenamiento, todos de implementación propia, y contrasta su comportamiento real con su complejidad teórica:

- **Cuadráticos, O(n²):** Bubble Sort optimizado, Selection Sort e Insertion Sort.
- **Logarítmicos, O(n log n):** Merge Sort, Quick Sort (partición de Lomuto con el último elemento como pivote) y Heap Sort.

Cada algoritmo reporta el número de **comparaciones**, el número de **intercambios** y el **tiempo de ejecución en milisegundos**. El experimento de complejidad ejecuta los seis algoritmos con n = 1,000, 10,000 y 50,000 en los casos aleatorio, ordenado e inverso, y muestra una tabla comparativa. Si Quick Sort se desborda con datos ordenados o inversos, el programa lo reporta y explica la causa.

El reporte con el análisis de complejidad está en [docs/](docs/).

## Estructura

| Carpeta | Contenido |
| --- | --- |
| [src/entrega-final/](src/entrega-final/) | Entrega final: [programa principal](src/entrega-final/Equipo1_PI_EntregaFinal.py) y [los seis algoritmos](src/entrega-final/ordenamientos.py). |
| [src/avance-2/](src/avance-2/) | Avance 2: Selection Sort, Insertion Sort, casos de prueba y comparación de tiempos. |
| [src/avance-1/](src/avance-1/) | Avance 1: registro de matrículas, Bubble Sort optimizado y búsqueda binaria. |
| [docs/](docs/) | Reporte final en PDF. |

## Requisitos

- Python 3 (probado con 3.9 y 3.14).
- Solo usa la biblioteca estándar; no requiere instalar nada.

## Ejecución

Desde la raíz del repositorio:

```sh
python3 src/entrega-final/Equipo1_PI_EntregaFinal.py
```

En Windows, usa `python` en lugar de `python3`.

| Opción | Qué hace |
| --- | --- |
| 1 | Ingresar una matrícula. |
| 2 | Mostrar las matrículas. |
| 3 | Ordenar con uno de los seis algoritmos y ver sus comparaciones, intercambios y tiempo. |
| 4 | Buscar una matrícula con búsqueda binaria. |
| 5 | Generar un caso de prueba: aleatorio, ordenado o inverso. |
| 6 | Comparar los seis algoritmos en los tres casos con el tamaño que elijas. |
| 7 | Experimento de complejidad: n = 1,000, 10,000 y 50,000 en los tres casos. Tarda varios minutos por los algoritmos cuadráticos con n = 50,000. |
| 8 | Salir. |

Los avances anteriores se pueden consultar con:

```sh
python3 src/avance-2/EquipoX_PI_SegundaEntrega.py
python3 src/avance-1/Equipo1_ProyectoIntegrador.py
```
