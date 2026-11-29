"""Los seis algoritmos de ordenamiento del proyecto, todos de implementación propia.

No se usa ninguna función de ordenamiento de la librería de Python.
Cada función ordena la lista que recibe en el mismo arreglo (de menor a mayor).

Cuadráticos (avances 1 y 2): Bubble Sort optimizado, Selection Sort, Insertion Sort.
Logarítmicos (entrega final): Merge Sort, Quick Sort (Lomuto) y Heap Sort.
"""


# ----------------------------------------------------------------------------
# Algoritmos cuadráticos, O(n²)
# ----------------------------------------------------------------------------
def bubble_sort_optimizado(datos):
    """Ordena en el mismo arreglo; termina si una pasada no intercambia."""
    for limite in range(len(datos) - 1, 0, -1):
        hubo_intercambio = False
        for j in range(limite):
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
                hubo_intercambio = True
        if not hubo_intercambio:
            break


def selection_sort(datos):
    """Busca el mínimo y hace como máximo un intercambio por pasada."""
    for i in range(len(datos) - 1):
        indice_minimo = i
        for j in range(i + 1, len(datos)):
            if datos[j] < datos[indice_minimo]:
                indice_minimo = j
        if indice_minimo != i:
            datos[i], datos[indice_minimo] = datos[indice_minimo], datos[i]


def insertion_sort(datos):
    """Inserta cada elemento en el prefijo ordenado mediante desplazamientos."""
    for i in range(1, len(datos)):
        actual = datos[i]
        j = i - 1
        while j >= 0 and datos[j] > actual:
            datos[j + 1] = datos[j]
            j -= 1
        if j + 1 != i:
            datos[j + 1] = actual


# ----------------------------------------------------------------------------
# Algoritmos logarítmicos, O(n log n) (Quick Sort: O(n²) en el peor caso)
# ----------------------------------------------------------------------------
def merge_sort(datos):
    """Divide y vencerás: ordena cada mitad y luego las mezcla.

    Recurrencia: T(n) = 2T(n/2) + O(n)  ->  Θ(n log n) en todos los casos.
    Usa un arreglo auxiliar de tamaño n (no es in-place) y es estable.
    """
    auxiliar = [0] * len(datos)
    _merge_sort(datos, auxiliar, 0, len(datos) - 1)


def _merge_sort(datos, auxiliar, inicio, fin):
    if inicio >= fin:
        return
    medio = (inicio + fin) // 2
    _merge_sort(datos, auxiliar, inicio, medio)
    _merge_sort(datos, auxiliar, medio + 1, fin)
    _mezclar(datos, auxiliar, inicio, medio, fin)


def _mezclar(datos, auxiliar, inicio, medio, fin):
    """Mezcla datos[inicio..medio] y datos[medio+1..fin], que ya están ordenados."""
    for k in range(inicio, fin + 1):
        auxiliar[k] = datos[k]
    i, j = inicio, medio + 1
    for k in range(inicio, fin + 1):
        if i > medio:                       # la mitad izquierda ya se agotó
            datos[k] = auxiliar[j]
            j += 1
        elif j > fin:                       # la mitad derecha ya se agotó
            datos[k] = auxiliar[i]
            i += 1
        elif auxiliar[j] < auxiliar[i]:     # estricto (<) para conservar la estabilidad
            datos[k] = auxiliar[j]
            j += 1
        else:
            datos[k] = auxiliar[i]
            i += 1


def quick_sort(datos):
    """Quick Sort con partición de Lomuto y el ÚLTIMO elemento como pivote.

    Caso promedio: O(n log n). Peor caso: O(n²), cuando el pivote siempre queda
    en un extremo (datos ya ordenados o en orden inverso). En ese caso la
    recursión llega a profundidad n y Python lanza RecursionError al pasar su
    límite de llamadas anidadas (unas 1,000): eso es el desbordamiento de pila.
    """
    _quick_sort(datos, 0, len(datos) - 1)


def _quick_sort(datos, bajo, alto):
    if bajo < alto:
        p = particion_lomuto(datos, bajo, alto)
        _quick_sort(datos, bajo, p - 1)
        _quick_sort(datos, p + 1, alto)


def particion_lomuto(datos, bajo, alto):
    """Deja el pivote (datos[alto]) en su posición final y devuelve ese índice."""
    pivote = datos[alto]
    i = bajo - 1                            # frontera de los elementos <= pivote
    for j in range(bajo, alto):
        if datos[j] <= pivote:
            i += 1
            datos[i], datos[j] = datos[j], datos[i]
    datos[i + 1], datos[alto] = datos[alto], datos[i + 1]
    return i + 1


def heap_sort(datos):
    """Construye un montículo de máximos y extrae el mayor al final, una y otra vez.

    Θ(n log n) en todos los casos, in-place y no estable.
    """
    n = len(datos)
    # 1) Construir el montículo: hundir cada nodo interno, del último al primero.
    for i in range(n // 2 - 1, -1, -1):
        _hundir(datos, i, n)
    # 2) Mover la raíz (el máximo) al final y restaurar el montículo restante.
    for fin in range(n - 1, 0, -1):
        datos[0], datos[fin] = datos[fin], datos[0]
        _hundir(datos, 0, fin)


def _hundir(datos, i, tamano):
    """Baja datos[i] hasta que sea mayor o igual que sus dos hijos."""
    while True:
        mayor = i
        izquierdo, derecho = 2 * i + 1, 2 * i + 2
        if izquierdo < tamano and datos[izquierdo] > datos[mayor]:
            mayor = izquierdo
        if derecho < tamano and datos[derecho] > datos[mayor]:
            mayor = derecho
        if mayor == i:
            return
        datos[i], datos[mayor] = datos[mayor], datos[i]
        i = mayor


ALGORITMOS = (
    ("Bubble Sort optimizado", bubble_sort_optimizado),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort (Lomuto)", quick_sort),
    ("Heap Sort", heap_sort),
)


# ----------------------------------------------------------------------------
# Verificación del resultado (se revisa a mano, sin funciones de librería)
# ----------------------------------------------------------------------------
def esta_ordenado(datos):
    """True si cada elemento es menor o igual que el siguiente."""
    for i in range(len(datos) - 1):
        if datos[i] > datos[i + 1]:
            return False
    return True


def mismos_elementos(a, b):
    """True si a y b tienen exactamente los mismos valores (con repeticiones)."""
    if len(a) != len(b):
        return False
    conteo = {}
    for valor in a:
        conteo[valor] = conteo.get(valor, 0) + 1
    for valor in b:
        if conteo.get(valor, 0) == 0:
            return False
        conteo[valor] -= 1
    return True


def ordenamiento_correcto(original, resultado):
    return esta_ordenado(resultado) and mismos_elementos(original, resultado)
