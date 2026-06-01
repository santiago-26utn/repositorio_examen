def es_numero(cadena):
    if len(cadena) == 0:
        return False
    i = 0
    while i < len(cadena):
        if ord(cadena[i]) < ord("0") or ord(cadena[i]) > ord("9"):
            return False
        i += 1
    return True

def cargar_notas():

    notas = []
    cantidad_notas = 5
    i = 0

    while i < cantidad_notas:
        cargado = False

        while not cargado:
            cadena = input(f"Ingrese nota del estudiante {i + 1}: ")
            if not es_numero(cadena):

                print("ERROR INGRESE UN NUMERO VALIDO")

            else:
                nota = int(cadena)
                if nota < 1 or nota > 10:
                    print(("ERROR LA NOTA DEBE ESTAR ENTRE 1 Y 10"))

                else:
                    notas.append(nota)
                    cargado = True

        i += 1
    return notas

def mostrar_notas(notas):
    i = 0
    while i < len(notas):
        print(f"Estudiante {i + 1}: {notas[i]}")
        i += 1


def obtener_maximo(notas):
    maximo = notas[0]
    i = 1
    while i < len(notas):
        if notas[i] > maximo:
            maximo = notas[i]
        i += 1
    return maximo

def obtener_minimo(notas):
    minimo = notas[0]
    i = 1
    while i < len(notas):
        if notas[i] < minimo:
            minimo = notas[i]
        i += 1
    return minimo



def calcular_promedio(notas):
    total = 0
    i = 0
    while i < len(notas):
        total += notas[i]
        i += 1
    return total / len(notas)

def mostrar_aprobados(notas):
    encontrados = 0
    i = 0
    while i < len(notas):
        if notas[i] >= 6:
            print(f"Estudiante {i + 1}: {notas[i]}")
            encontrados += 1
        i += 1
    if encontrados == 0:
        print("No hay estudiantes aprobados.")   
