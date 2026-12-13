import facturas


def setup_function():
    facturas.facturas.clear()


def test_crear_agrega_factura_pendiente():
    facturas.crear("Cliente A", "Servicio", 100000)
    assert facturas.facturas[0]["estado"] == "pendiente"


def test_crear_rechaza_valor_no_positivo():
    facturas.crear("Cliente A", "Servicio", 0)
    assert facturas.facturas == []


def test_marcar_pagada_cambia_estado():
    facturas.crear("Cliente A", "Servicio", 100000)
    facturas.marcar_pagada(1)
    assert facturas.facturas[0]["estado"] == "pagada"


def test_reporte_muestra_total_pendiente(capsys):
    facturas.crear("Cliente A", "Servicio", 100000)
    facturas.reporte()
    assert "Total pendiente: $100,000" in capsys.readouterr().out

def test_formatear_factura_con_y_sin_iva():
    f = {"id": 1, "cliente": "A", "descripcion": "S", "valor": 100000, "estado": "pendiente"}
    assert facturas.formatear_factura(f) == "1. A | S | $100,000 | pendiente"
    assert facturas.formatear_factura(f, incluir_iva=True) == "1. A | S | $100,000 | IVA: $19,000 | Total: $119,000 | pendiente"

def test_calcular_iva():
    assert round(facturas.calcular_iva(100000)) == 19000


def test_buscar_por_id_existente_y_no_existente():
    facturas.crear("Cliente A", "Servicio", 100000)
    assert facturas.buscar_por_id(1)["cliente"] == "Cliente A"
    assert facturas.buscar_por_id(99) is None


def test_marcar_pagada_con_numero_inexistente(capsys):
    facturas.marcar_pagada(99)
    assert "No existe una factura" in capsys.readouterr().out