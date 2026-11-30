# Historias de usuario - ContaNube (prototipo)

Proyecto: prototipo en Python de una plataforma de facturación para pequeñas empresas.

| ID | Historia de usuario | Criterios de aceptación | Responsable | Rama |
|---|---|---|---|---|
| HU-01 | Como contador, quiero crear una factura con cliente, descripción y valor, para registrar una venta. | La factura aparece en la lista con estado "pendiente". No se permite un valor menor o igual a cero. | Yimmy Rosero | feature/hu-01-crear-factura |
| HU-02 | Como contador, quiero ver el IVA (19 %) y el total de cada factura, para conocer el valor a cobrar. | Al listar, cada factura muestra el IVA y el total. | Marolin Manjarres | feature/hu-02-calcular-iva |
| HU-03 | Como contador, quiero marcar una factura como pagada, para llevar el control de cobros. | El estado de la factura cambia a "pagada". Si el número no existe, se muestra un mensaje. | Marolin Manjarres | feature/hu-03-marcar-pagada |
| HU-04 | Como contador, quiero filtrar las facturas por estado, para ver solo las pendientes o las pagadas. | El filtro muestra únicamente las facturas del estado elegido. | Yimmy Rosero | feature/hu-04-filtrar-estado |
| HU-05 | Como gerente, quiero un reporte del total facturado y del total pendiente, para tomar decisiones. | El reporte muestra ambos valores sumando las facturas. | Yimmy Rosero y Marolin Manjarres | feature/hu-05-reporte-totales |