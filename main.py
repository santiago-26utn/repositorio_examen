from sistema_notas import *




notas = []

while True:
    print("\n=============================")
    print("   SISTEMA DE NOTAS")
    print("=============================")
    print("1. Cargar notas")
    print("2. Mostrar notas")
    print("3. Nota más alta")
    print("4. Nota más baja")
    print("5. Promedio general")
    print("6. Estudiantes aprobados")
    print("0. Salir")
    print("=============================")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        notas = cargar_notas()
        print("Notas cargadas correctamente.")

    elif opcion in ["2", "3", "4", "5", "6"]:
        if len(notas) == 0:
            print("Error: primero debe cargar las notas (opción 1).")
        else:
            if opcion == "2":
                mostrar_notas(notas)
            elif opcion == "3":
                print(f"Nota más alta: {obtener_maximo(notas)}")
            elif opcion == "4":
                print(f"Nota más baja: {obtener_minimo(notas)}")
            elif opcion == "5":
                print(f"Promedio general: {calcular_promedio(notas):.2f}")
            elif opcion == "6":
                mostrar_aprobados(notas)

    elif opcion == "0":
        print("Saliendo del sistema. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Ingrese un número del 0 al 6.")


