facturas = [
    {"id": 1, "cliente": "Ferretería El Tornillo", "descripcion": "Venta de materiales", "valor": 500000, "estado": "pendiente"},
    {"id": 2, "cliente": "Panadería La Espiga", "descripcion": "Servicio de contabilidad", "valor": 300000, "estado": "pagada"},
]


def listar():
    if not facturas:
        print("No hay facturas registradas.")
        return
    for f in facturas:
        print(f"{f['id']}. {f['cliente']} | {f['descripcion']} | ${f['valor']:,} | {f['estado']}")