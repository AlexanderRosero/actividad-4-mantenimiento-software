import facturas


def menu():
    while True:
        print("\n=== ContaNube (prototipo) ===")
        print("1. Listar facturas")
        print("0. Salir")
        opcion = input("Opción: ")
        if opcion == "1":
            facturas.listar()
        elif opcion == "0":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()