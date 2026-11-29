"""Proyecto integrador · Entrega final · Equipo 1 · Análisis de Algoritmos.

Conserva el menú de los avances 1 y 2 (registro de matrículas, ordenamiento,
búsqueda binaria, casos de prueba y comparación) y agrega los algoritmos
logarítmicos: Merge Sort, Quick Sort (Lomuto) y Heap Sort.

Ejecución, desde la raíz del repositorio:
    python3 src/entrega-final/Equipo1_PI_EntregaFinal.py
"""
from random import Random
from statistics import median
from time import perf_counter_ns

from ordenamientos import ALGORITMOS, bubble_sort_optimizado, ordenamiento_correcto

TAMANO_PREDETERMINADO = 5_000
SEMILLA_PREDETERMINADA = 2026
REPETICIONES_PREDETERMINADAS = 3
NOMBRES_CASOS = ("Aleatorios", "Ordenados", "Inversos")
LETRAS = ("a", "b", "c", "d", "e", "f")
DESBORDAMIENTO = "DESBORDAMIENTO"


def leer_entero(mensaje, minimo=1, predeterminado=None):
    while True:
        entrada = input(mensaje).strip()
        if not entrada and predeterminado is not None:
            return predeterminado
        try:
            valor = int(entrada)
            if valor >= minimo:
                return valor
            print(f"El valor debe ser mayor o igual que {minimo}.")
        except ValueError:
            print("Ingresa un número entero válido.")


def leer_matricula(mensaje):
    return leer_entero(mensaje)


def ingresar_matricula(matriculas):
    matricula = leer_matricula("Matrícula que deseas agregar: ")
    matriculas.append(matricula)
    print("Matrícula agregada correctamente.")


def mostrar_matriculas(matriculas):
    if not matriculas:
        print("No hay matrículas registradas.")
    elif len(matriculas) <= 30:
        print("Matrículas registradas:", matriculas)
    else:
        print(f"Total de matrículas: {len(matriculas):,}")
        print("Primeras 15:", matriculas[:15])
        print("Últimas 15: ", matriculas[-15:])


def generar_casos(tamano, semilla=SEMILLA_PREDETERMINADA):
    """Genera tres órdenes de los mismos enteros positivos, sin duplicados."""
    if tamano < 1:
        raise ValueError("El tamaño debe ser mayor que cero.")
    ordenados = list(range(1, tamano + 1))
    aleatorios = ordenados.copy()
    Random(semilla).shuffle(aleatorios)
    return {
        "Aleatorios": aleatorios,
        "Ordenados": ordenados,
        "Inversos": ordenados[::-1],
    }


def medir_ordenamiento(algoritmo, datos):
    """Ordena una copia y devuelve (copia, tiempo en ms).

    Si el algoritmo se desborda (RecursionError), devuelve (None, DESBORDAMIENTO).
    """
    copia = list(datos)
    inicio = perf_counter_ns()
    try:
        algoritmo(copia)
    except RecursionError:
        return None, DESBORDAMIENTO
    fin = perf_counter_ns()
    return copia, (fin - inicio) / 1_000_000


def explicar_desbordamiento(nombre):
    print(f"{nombre}: DESBORDAMIENTO DE PILA (RecursionError).")
    print("  Con partición de Lomuto y el último elemento como pivote, en datos ordenados")
    print("  o inversos el pivote siempre queda en un extremo: cada llamada solo quita un")
    print("  elemento y la recursión llega a profundidad n, mayor que el límite de Python")
    print("  (unas 1,000 llamadas anidadas). Es el peor caso de Quick Sort, O(n²).")


def comparar_algoritmos(casos, repeticiones=REPETICIONES_PREDETERMINADAS):
    """Compara con copias nuevas y conserva los tiempos de cada ejecución."""
    if repeticiones < 1:
        raise ValueError("Debe realizarse al menos una repetición.")
    resultados = {}
    for nombre_caso, datos in casos.items():
        resultados[nombre_caso] = {}
        for nombre_algoritmo, algoritmo in ALGORITMOS:
            tiempos = []
            for _ in range(repeticiones):
                ordenados, tiempo_ms = medir_ordenamiento(algoritmo, datos)
                if tiempo_ms == DESBORDAMIENTO:
                    tiempos = DESBORDAMIENTO
                    break
                if not ordenamiento_correcto(datos, ordenados):
                    raise RuntimeError(
                        f"{nombre_algoritmo} no ordenó correctamente {nombre_caso}."
                    )
                tiempos.append(tiempo_ms)
            resultados[nombre_caso][nombre_algoritmo] = tiempos
    return resultados


def mostrar_tabla_comparativa(resultados):
    """Muestra la mediana en ms de cada método para cada caso."""
    encabezado = (
        f"{'Algoritmo':<25} | {'Caso 1: aleatorios':>20} | "
        f"{'Caso 2: ordenados':>20} | {'Caso 3: inversos':>20}"
    )
    print("\nTABLA COMPARATIVA — MEDIANA DEL TIEMPO (ms)")
    print(encabezado)
    print("-" * len(encabezado))
    hubo_desbordamiento = False
    for nombre_algoritmo, _ in ALGORITMOS:
        columnas = []
        for caso in NOMBRES_CASOS:
            tiempos = resultados[caso][nombre_algoritmo]
            if tiempos == DESBORDAMIENTO:
                columnas.append(f"{DESBORDAMIENTO:>20}")
                hubo_desbordamiento = True
            else:
                columnas.append(f"{median(tiempos):20.6f}")
        print(f"{nombre_algoritmo:<25} | " + " | ".join(columnas))
    if hubo_desbordamiento:
        print()
        explicar_desbordamiento("Quick Sort (Lomuto)")


def seleccionar_algoritmo():
    while True:
        print("\nMENÚ DE ALGORITMOS DE ORDENAMIENTO")
        print("  Cuadráticos, O(n²):")
        for letra, (nombre, _) in zip(LETRAS[:3], ALGORITMOS[:3]):
            print(f"  {letra}) {nombre}")
        print("  Logarítmicos, O(n log n):")
        for letra, (nombre, _) in zip(LETRAS[3:], ALGORITMOS[3:]):
            print(f"  {letra}) {nombre}")
        print("  0) Volver")
        opcion = input("Selecciona de la a a la f: ").strip().lower()
        if opcion == "0":
            return None
        if opcion in LETRAS:
            return ALGORITMOS[LETRAS.index(opcion)]
        print("Opción inválida. Selecciona de la a a la f, o 0.")


def pedir_tamano():
    print("Bubble, Selection e Insertion Sort pueden requerir tiempo cuadrático, O(n²).")
    return leer_entero(
        f"Cantidad de elementos [Enter = {TAMANO_PREDETERMINADO}]: ",
        predeterminado=TAMANO_PREDETERMINADO,
    )


def generar_datos_menu():
    while True:
        print("\n1. Caso 1: datos aleatorios")
        print("2. Caso 2: datos ya ordenados")
        print("3. Caso 3: datos en orden inverso")
        print("0. Volver")
        opcion = input("Selecciona el caso: ").strip()
        if opcion == "0":
            return None
        if opcion in ("1", "2", "3"):
            break
        print("Opción inválida. Selecciona del 0 al 3.")
    tamano = pedir_tamano()
    nombre_caso = NOMBRES_CASOS[int(opcion) - 1]
    datos = generar_casos(tamano)[nombre_caso]
    print(f"Se cargaron {tamano:,} elementos. Caso: {nombre_caso}.")
    return datos, nombre_caso == "Ordenados" or tamano == 1


def ejecutar_comparacion_menu():
    tamano = pedir_tamano()
    repeticiones = leer_entero(
        f"Repeticiones por algoritmo y caso "
        f"[Enter = {REPETICIONES_PREDETERMINADAS}]: ",
        predeterminado=REPETICIONES_PREDETERMINADAS,
    )
    casos = generar_casos(tamano)
    print(f"\nComparando los seis algoritmos con {tamano:,} elementos en los tres casos...")
    resultados = comparar_algoritmos(casos, repeticiones)
    mostrar_tabla_comparativa(resultados)
    print(f"Repeticiones por algoritmo y caso: {repeticiones}.")
    print(f"Semilla para reproducir el caso aleatorio: {SEMILLA_PREDETERMINADA}.")
    print("Cada ejecución recibe una copia nueva del mismo caso.")
    print("El tiempo excluye generación, copia, verificación e impresión.")
    print("La tabla muestra la mediana de las ejecuciones en milisegundos.")


def busqueda_binaria(matriculas, objetivo):
    """Busca sobre un arreglo que debe estar ordenado de forma ascendente."""
    izquierda = 0
    derecha = len(matriculas) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if matriculas[medio] == objetivo:
            return medio
        if matriculas[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1


def buscar_matricula(matriculas):
    objetivo = leer_matricula("Matrícula que deseas buscar: ")
    inicio = perf_counter_ns()
    indice = busqueda_binaria(matriculas, objetivo)
    fin = perf_counter_ns()
    if indice != -1:
        print(f"El alumno con matrícula {objetivo} está registrado.")
        print(f"Índice en el arreglo ordenado: {indice} (inicia en 0).")
    else:
        print(f"La matrícula {objetivo} no está registrada.")
    print(f"Tiempo de búsqueda: {(fin - inicio) / 1_000_000:.6f} ms")


def main():
    matriculas = []
    ordenado = True
    while True:
        print("\nMENÚ PRINCIPAL")
        print("1. Ingresar matrícula")
        print("2. Mostrar matrículas")
        print("3. Ordenar matrículas (seleccionar algoritmo)")
        print("4. Buscar matrícula (búsqueda binaria)")
        print("5. Generar y cargar un caso de prueba")
        print("6. Comparar los seis algoritmos en los tres casos")
        print("7. Salir")
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "1":
            ingresar_matricula(matriculas)
            ordenado = False
        elif opcion == "2":
            mostrar_matriculas(matriculas)
        elif opcion == "3":
            if not matriculas:
                print("Primero ingresa matrículas o genera un caso de prueba.")
                continue
            seleccion = seleccionar_algoritmo()
            if seleccion is None:
                continue
            nombre, algoritmo = seleccion
            resultado, tiempo_ms = medir_ordenamiento(algoritmo, matriculas)
            if tiempo_ms == DESBORDAMIENTO:
                explicar_desbordamiento(nombre)
                print("Las matrículas se quedan como estaban.")
                continue
            matriculas[:] = resultado
            ordenado = True
            print(f"{nombre}: {tiempo_ms:.6f} ms")
            mostrar_matriculas(matriculas)
        elif opcion == "4":
            if not matriculas:
                print("No hay matrículas registradas.")
                continue
            if not ordenado:
                bubble_sort_optimizado(matriculas)
                ordenado = True
                print("El arreglo se ordenó antes de la búsqueda binaria.")
            buscar_matricula(matriculas)
        elif opcion == "5":
            generado = generar_datos_menu()
            if generado is not None:
                matriculas, ordenado = generado
        elif opcion == "6":
            ejecutar_comparacion_menu()
        elif opcion == "7":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida. Selecciona del 1 al 7.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")
