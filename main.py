import facturas


def menu():
    while True:
        print("\n=== ContaNube (prototipo) ===")
        print("1. Listar facturas")
        print("2. Crear factura")
        print("3. Marcar factura como pagada")
        print("4. Filtrar por estado")
        print("5. Reporte de totales")
        print("0. Salir")
        opcion = input("Opción: ")
        if opcion == "1":
            facturas.listar()
        elif opcion == "2":
            cliente = input("Cliente: ")
            descripcion = input("Descripción: ")
            try:
                valor = int(input("Valor: "))
            except ValueError:
                print("Valor no válido.")
                continue
            facturas.crear(cliente, descripcion, valor)
        elif opcion == "3":
            try:
                facturas.marcar_pagada(int(input("Número de factura: ")))
            except ValueError:
                print("Número no válido.")
        elif opcion == "4":
            estado = input("Estado (pendiente/pagada): ").strip().lower()
            facturas.filtrar(estado)
        elif opcion == "5":
            facturas.reporte()
        elif opcion == "0":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()