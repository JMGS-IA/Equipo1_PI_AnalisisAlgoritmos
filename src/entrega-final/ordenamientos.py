class Metricas:
    def __init__(self):
        self.comparaciones = 0
        self.intercambios = 0


def bubble_sort_optimizado(datos, m):
    comparaciones = intercambios = 0
    for limite in range(len(datos) - 1, 0, -1):
        hubo_intercambio = False
        for j in range(limite):
            comparaciones += 1
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
                intercambios += 1
                hubo_intercambio = True
        if not hubo_intercambio:
            break
    m.comparaciones += comparaciones
    m.intercambios += intercambios


def selection_sort(datos, m):
    comparaciones = intercambios = 0
    for i in range(len(datos) - 1):
        indice_minimo = i
        for j in range(i + 1, len(datos)):
            comparaciones += 1
            if datos[j] < datos[indice_minimo]:
                indice_minimo = j
        if indice_minimo != i:
            datos[i], datos[indice_minimo] = datos[indice_minimo], datos[i]
            intercambios += 1
    m.comparaciones += comparaciones
    m.intercambios += intercambios


def insertion_sort(datos, m):
    comparaciones = intercambios = 0
    for i in range(1, len(datos)):
        actual = datos[i]
        j = i - 1
        while j >= 0:
            comparaciones += 1
            if datos[j] <= actual:
                break
            datos[j + 1] = datos[j]
            intercambios += 1
            j -= 1
        if j + 1 != i:
            datos[j + 1] = actual
    m.comparaciones += comparaciones
    m.intercambios += intercambios


def merge_sort(datos, m):
    auxiliar = [0] * len(datos)
    _merge_sort(datos, auxiliar, 0, len(datos) - 1, m)


def _merge_sort(datos, auxiliar, inicio, fin, m):
    if inicio >= fin:
        return
    medio = (inicio + fin) // 2
    _merge_sort(datos, auxiliar, inicio, medio, m)
    _merge_sort(datos, auxiliar, medio + 1, fin, m)
    _mezclar(datos, auxiliar, inicio, medio, fin, m)


def _mezclar(datos, auxiliar, inicio, medio, fin, m):
    for k in range(inicio, fin + 1):
        auxiliar[k] = datos[k]
    i, j = inicio, medio + 1
    for k in range(inicio, fin + 1):
        if i > medio:
            datos[k] = auxiliar[j]
            j += 1
        elif j > fin:
            datos[k] = auxiliar[i]
            i += 1
        else:
            m.comparaciones += 1
            if auxiliar[j] < auxiliar[i]:
                datos[k] = auxiliar[j]
                j += 1
            else:
                datos[k] = auxiliar[i]
                i += 1
        m.intercambios += 1


def quick_sort(datos, m):
    _quick_sort(datos, 0, len(datos) - 1, m)


def _quick_sort(datos, bajo, alto, m):
    if bajo < alto:
        p = particion_lomuto(datos, bajo, alto, m)
        _quick_sort(datos, bajo, p - 1, m)
        _quick_sort(datos, p + 1, alto, m)


def particion_lomuto(datos, bajo, alto, m):
    pivote = datos[alto]
    i = bajo - 1
    for j in range(bajo, alto):
        m.comparaciones += 1
        if datos[j] <= pivote:
            i += 1
            datos[i], datos[j] = datos[j], datos[i]
            m.intercambios += 1
    datos[i + 1], datos[alto] = datos[alto], datos[i + 1]
    m.intercambios += 1
    return i + 1


def heap_sort(datos, m):
    n = len(datos)
    for i in range(n // 2 - 1, -1, -1):
        _hundir(datos, i, n, m)
    for fin in range(n - 1, 0, -1):
        datos[0], datos[fin] = datos[fin], datos[0]
        m.intercambios += 1
        _hundir(datos, 0, fin, m)


def _hundir(datos, i, tamano, m):
    while True:
        mayor = i
        izquierdo, derecho = 2 * i + 1, 2 * i + 2
        if izquierdo < tamano:
            m.comparaciones += 1
            if datos[izquierdo] > datos[mayor]:
                mayor = izquierdo
        if derecho < tamano:
            m.comparaciones += 1
            if datos[derecho] > datos[mayor]:
                mayor = derecho
        if mayor == i:
            return
        datos[i], datos[mayor] = datos[mayor], datos[i]
        m.intercambios += 1
        i = mayor


ALGORITMOS = (
    ("Bubble Sort optimizado", bubble_sort_optimizado),
    ("Selection Sort", selection_sort),
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort (Lomuto)", quick_sort),
    ("Heap Sort", heap_sort),
)


def esta_ordenado(datos):
    for i in range(len(datos) - 1):
        if datos[i] > datos[i + 1]:
            return False
    return True


def mismos_elementos(a, b):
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
