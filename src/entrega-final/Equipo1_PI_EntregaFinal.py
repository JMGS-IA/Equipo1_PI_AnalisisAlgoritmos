from random import Random
from statistics import median
from time import perf_counter_ns

from ordenamientos import ALGORITMOS, Metricas, bubble_sort_optimizado, ordenamiento_correcto

TAMANO_PREDETERMINADO = 5_000
SEMILLA_PREDETERMINADA = 2026
REPETICIONES_PREDETERMINADAS = 3
TAMANOS_EXPERIMENTO = (1_000, 10_000, 50_000)
NOMBRES_CASOS = ("Aleatorios", "Ordenados", "Inversos")
LETRAS = ("a", "b", "c", "d", "e", "f")
DESBORDAMIENTO = "DESBORDAMIENTO"
NOTA_INTERCAMBIOS = (
    "Intercambios: en Insertion Sort se cuentan los desplazamientos y en Merge Sort las "
    "copias al arreglo,\nporque estos dos algoritmos no intercambian pares de elementos."
)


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
    copia = list(datos)
    metricas = Metricas()
    inicio = perf_counter_ns()
    try:
        algoritmo(copia, metricas)
    except RecursionError:
        return None, metricas, DESBORDAMIENTO
    fin = perf_counter_ns()
    return copia, metricas, (fin - inicio) / 1_000_000


def explicar_desbordamiento(nombre):
    print(f"{nombre}: DESBORDAMIENTO DE PILA (RecursionError).")
    print("  Con partición de Lomuto y el último elemento como pivote, en datos ordenados")
    print("  o inversos el pivote siempre queda en un extremo: cada llamada solo quita un")
    print("  elemento y la recursión llega a profundidad n, mayor que el límite de Python")
    print("  (unas 1,000 llamadas anidadas). Es el peor caso de Quick Sort, O(n²).")


def mostrar_metricas(nombre, metricas, tiempo_ms):
    print(f"\n{nombre}")
    print(f"  Comparaciones: {metricas.comparaciones:,}")
    print(f"  Intercambios:  {metricas.intercambios:,}")
    print(f"  Tiempo:        {tiempo_ms:.6f} ms")


def comparar_algoritmos(casos, repeticiones=REPETICIONES_PREDETERMINADAS):
    if repeticiones < 1:
        raise ValueError("Debe realizarse al menos una repetición.")
    resultados = {}
    for nombre_caso, datos in casos.items():
        resultados[nombre_caso] = {}
        for nombre_algoritmo, algoritmo in ALGORITMOS:
            tiempos = []
            metricas = None
            for _ in range(repeticiones):
                ordenados, metricas, tiempo_ms = medir_ordenamiento(algoritmo, datos)
                if tiempo_ms == DESBORDAMIENTO:
                    tiempos = DESBORDAMIENTO
                    break
                if not ordenamiento_correcto(datos, ordenados):
                    raise RuntimeError(
                        f"{nombre_algoritmo} no ordenó correctamente {nombre_caso}."
                    )
                tiempos.append(tiempo_ms)
            resultados[nombre_caso][nombre_algoritmo] = (metricas, tiempos)
    return resultados


def mostrar_tabla_comparativa(resultados, tamano):
    encabezado = (
        f"{'Algoritmo':<25} | {'Comparaciones':>15} | {'Intercambios':>15} | {'Tiempo (ms)':>14}"
    )
    hubo_desbordamiento = False
    for caso in NOMBRES_CASOS:
        print(f"\nCASO: {caso.upper()} (n = {tamano:,})")
        print(encabezado)
        print("-" * len(encabezado))
        for nombre_algoritmo, _ in ALGORITMOS:
            metricas, tiempos = resultados[caso][nombre_algoritmo]
            if tiempos == DESBORDAMIENTO:
                hubo_desbordamiento = True
                print(f"{nombre_algoritmo:<25} | {DESBORDAMIENTO:>50}")
            else:
                print(
                    f"{nombre_algoritmo:<25} | {metricas.comparaciones:>15,} | "
                    f"{metricas.intercambios:>15,} | {median(tiempos):>14.6f}"
                )
    print()
    print(NOTA_INTERCAMBIOS)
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
    mostrar_tabla_comparativa(resultados, tamano)
    print(f"\nRepeticiones por algoritmo y caso: {repeticiones}.")
    print(f"Semilla para reproducir el caso aleatorio: {SEMILLA_PREDETERMINADA}.")
    print("Cada ejecución recibe una copia nueva del mismo caso.")
    print("El tiempo excluye generación, copia, verificación e impresión.")
    print("La tabla muestra la mediana del tiempo de las ejecuciones en milisegundos.")


def experimento_complejidad():
    total = len(TAMANOS_EXPERIMENTO) * len(NOMBRES_CASOS) * len(ALGORITMOS)
    print("\nEXPERIMENTO DE COMPLEJIDAD")
    print(f"Seis algoritmos × tamaños {', '.join(f'{n:,}' for n in TAMANOS_EXPERIMENTO)} "
          f"× casos aleatorio, ordenado e inverso = {total} ejecuciones.")
    print("Con n = 50,000 los algoritmos cuadráticos pueden tardar varios minutos.\n")
    encabezado = (
        f"{'#':>3}  {'n':>6}  {'Caso':<10}  {'Algoritmo':<24} "
        f"{'Comparaciones':>15} {'Intercambios':>15} {'Tiempo (ms)':>14}"
    )
    print(encabezado)
    print("-" * len(encabezado))
    resultados = {}
    numero = 0
    for tamano in TAMANOS_EXPERIMENTO:
        casos = generar_casos(tamano)
        for nombre_caso in NOMBRES_CASOS:
            datos = casos[nombre_caso]
            for nombre_algoritmo, algoritmo in ALGORITMOS:
                numero += 1
                print(f"{numero:>3}  {tamano:>6,}  {nombre_caso:<10}  {nombre_algoritmo:<24} ",
                      end="", flush=True)
                ordenados, metricas, tiempo_ms = medir_ordenamiento(algoritmo, datos)
                if tiempo_ms == DESBORDAMIENTO:
                    print(f"{DESBORDAMIENTO:>46}")
                elif not ordenamiento_correcto(datos, ordenados):
                    raise RuntimeError(f"{nombre_algoritmo} no ordenó correctamente {nombre_caso}.")
                else:
                    print(f"{metricas.comparaciones:>15,} {metricas.intercambios:>15,} "
                          f"{tiempo_ms:>14.3f}")
                resultados[(tamano, nombre_caso, nombre_algoritmo)] = (metricas, tiempo_ms)
    mostrar_tabla_experimento(resultados)
    return resultados


def mostrar_tabla_experimento(resultados):
    columnas = "".join(f" | {'n = ' + format(n, ','):>14}" for n in TAMANOS_EXPERIMENTO)
    encabezado = f"{'Algoritmo':<24}{columnas}"
    print("\nTABLA COMPARATIVA — TIEMPO DE EJECUCIÓN (ms) CONTRA n")
    hubo_desbordamiento = False
    for nombre_caso in NOMBRES_CASOS:
        print(f"\nCaso: {nombre_caso}")
        print(encabezado)
        print("-" * len(encabezado))
        for nombre_algoritmo, _ in ALGORITMOS:
            celdas = []
            for tamano in TAMANOS_EXPERIMENTO:
                tiempo_ms = resultados[(tamano, nombre_caso, nombre_algoritmo)][1]
                if tiempo_ms == DESBORDAMIENTO:
                    hubo_desbordamiento = True
                    celdas.append(f" | {DESBORDAMIENTO:>14}")
                else:
                    celdas.append(f" | {tiempo_ms:>14.3f}")
            print(f"{nombre_algoritmo:<24}" + "".join(celdas))
    print()
    print(NOTA_INTERCAMBIOS)
    if hubo_desbordamiento:
        print()
        explicar_desbordamiento("Quick Sort (Lomuto)")
    print(f"\nSemilla del caso aleatorio: {SEMILLA_PREDETERMINADA}. "
          "Cada ejecución recibe una copia nueva de los datos.")


def busqueda_binaria(matriculas, objetivo):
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
        print("7. Experimento de complejidad (n = 1,000, 10,000 y 50,000)")
        print("8. Salir")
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
            resultado, metricas, tiempo_ms = medir_ordenamiento(algoritmo, matriculas)
            if tiempo_ms == DESBORDAMIENTO:
                explicar_desbordamiento(nombre)
                print("Las matrículas se quedan como estaban.")
                continue
            matriculas[:] = resultado
            ordenado = True
            mostrar_metricas(nombre, metricas, tiempo_ms)
            mostrar_matriculas(matriculas)
        elif opcion == "4":
            if not matriculas:
                print("No hay matrículas registradas.")
                continue
            if not ordenado:
                bubble_sort_optimizado(matriculas, Metricas())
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
            experimento_complejidad()
        elif opcion == "8":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida. Selecciona del 1 al 8.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")
