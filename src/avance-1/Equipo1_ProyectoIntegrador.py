from time import perf_counter_ns

def leer_matricula(mensaje):
    while True:
        try:
            matricula = int(input(mensaje))
            if matricula > 0:
                return matricula
            print("La matrícula debe ser mayor que cero.")
        except ValueError:
            print("Ingresa un número entero válido.")


def ingresar_matricula(matriculas):
    matricula = leer_matricula("Matrícula que deseas agregar: ")
    matriculas.append(matricula)
    print("Matrícula agregada correctamente.")


def mostrar_matriculas(matriculas):
    if matriculas:
        print("Matrículas registradas:", matriculas)
    else:
        print("No hay matrículas registradas.")


def bubble_sort_optimizado(matriculas):
    for limite in range(len(matriculas) - 1, 0, -1):
        hubo_intercambio = False

        for j in range(limite):
            if matriculas[j] > matriculas[j + 1]:
                matriculas[j], matriculas[j + 1] = (
                    matriculas[j + 1], matriculas[j]
                )
                hubo_intercambio = True

        if not hubo_intercambio:
            break


def busqueda_binaria(matriculas, objetivo):
    izquierda = 0
    derecha = len(matriculas) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if matriculas[medio] == objetivo:
            return medio
        elif matriculas[medio] < objetivo:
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

    tiempo_ms = (fin - inicio) / 1_000_000
    print(f"Tiempo de búsqueda: {tiempo_ms:.6f} ms")


def main():
    matriculas = []
    ordenado = True

    while True:
        print("1. Ingresar matrícula")
        print("2. Mostrar matrículas")
        print("3. Ordenar matrículas (Bubble Sort optimizado)")
        print("4. Buscar matrícula (búsqueda binaria)")
        print("5. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            ingresar_matricula(matriculas)
            ordenado = False
        elif opcion == "2":
            mostrar_matriculas(matriculas)
        elif opcion == "3":
            bubble_sort_optimizado(matriculas)
            ordenado = True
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
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida. Selecciona del 1 al 5.")


if __name__ == "__main__":
    main()
