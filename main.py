"""Menú de consola del prototipo ContaNube."""

import facturas


def leer_entero(mensaje, error):
    """Lee un entero; si no es válido, muestra el error y devuelve None."""
    try:
        return int(input(mensaje))
    except ValueError:
        print(error)
        return None


def menu():
    """Muestra el menú principal y ejecuta la opción elegida."""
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
            valor = leer_entero("Valor: ", "Valor no válido.")
            if valor is None:
                continue
            facturas.crear(cliente, descripcion, valor)
        elif opcion == "3":
            numero = leer_entero("Número de factura: ", "Número no válido.")
            if numero is not None:
                facturas.marcar_pagada(numero)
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
