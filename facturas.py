facturas = [
    {"id": 1, "cliente": "Ferretería El Tornillo", "descripcion": "Venta de materiales", "valor": 500000, "estado": "pendiente"},
    {"id": 2, "cliente": "Panadería La Espiga", "descripcion": "Servicio de contabilidad", "valor": 300000, "estado": "pagada"},
]

def formatear_factura(f, incluir_iva=False):
    """Devuelve el texto de una factura; opcionalmente con IVA y total."""
    texto = f"{f['id']}. {f['cliente']} | {f['descripcion']} | ${f['valor']:,}"
    if incluir_iva:
        iva = f["valor"] * 0.19
        texto += f" | IVA: ${iva:,.0f} | Total: ${f['valor'] + iva:,.0f}"
    return texto + f" | {f['estado']}"

def listar():
    if not facturas:
        print("No hay facturas registradas.")
        return
    for f in facturas:
                print(formatear_factura(f, incluir_iva=True))

def crear(cliente, descripcion, valor):
    if valor <= 0:
        print("El valor debe ser mayor que cero.")
        return
    nuevo_id = max([f["id"] for f in facturas], default=0) + 1
    facturas.append({"id": nuevo_id, "cliente": cliente, "descripcion": descripcion, "valor": valor, "estado": "pendiente"})
    print(f"Factura {nuevo_id} creada.")


def marcar_pagada(id_factura):
    for f in facturas:
        if f["id"] == id_factura:
            f["estado"] = "pagada"
            print(f"Factura {id_factura} marcada como pagada.")
            return
    print("No existe una factura con ese número.")


def filtrar(estado):
    resultado = [f for f in facturas if f["estado"] == estado]
    if not resultado:
        print(f"No hay facturas {estado}s.")
        return
    for f in resultado:
                print(formatear_factura(f))


def reporte():
    total = sum(f["valor"] for f in facturas)
    pendiente = sum(f["valor"] for f in facturas if f["estado"] == "pendiente")
    print(f"Total facturado: ${total:,}")
    print(f"Total pendiente: ${pendiente:,}")