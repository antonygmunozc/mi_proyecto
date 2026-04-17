
ventas = [
    {"fecha": "2018-01-29", "producto": "Chocolates", "cantidad": 2000, "precio": 400},
    {"fecha": "2019-08-14", "producto": "Helados", "cantidad": 520, "precio": 225},
    {"fecha": "2020-03-05", "producto": "Facturas", "cantidad": 10000, "precio": 350},
    {"fecha": "2021-11-22", "producto": "Tortas", "cantidad": 300, "precio": 5000},
    {"fecha": "2022-05-05", "producto": "Alfajores", "cantidad": 2500, "precio": 550}
]


print("calculos de ingresos")

ingresos_totales = 0

for venta in ventas:
    ingresos_totales = venta["cantidad"] * venta["precio"]

print("Mis ingresos fueron:", ingresos_totales)


print("analisis del producto mas vendido")
ventas_por_producto = {}

for venta in ventas:
    prod = venta["producto"]
    ventas_por_producto[prod] = ventas_por_producto.get(prod, 0) + venta["cantidad"]


producto_mas_vendido = max(ventas_por_producto, key=ventas_por_producto.get)

print("Mi producto roducto más vendido fue:", producto_mas_vendido)


print("Promedio de Precio por Producto")
precios_por_producto = {}

for venta in ventas:
    prod = venta["producto"]
    total = venta["precio"] * venta["cantidad"]
    
    if prod not in precios_por_producto:
        precios_por_producto[prod] = {"total": 0, "cantidad": 0}
    
    precios_por_producto[prod]["total"] += total
    precios_por_producto[prod]["cantidad"] += venta["cantidad"]

for prod, datos in precios_por_producto.items():
    promedio = datos["total"] / datos["cantidad"]
    print(f"{prod} → {promedio}")


print("ventas por dia")
ingresos_por_dia = {}

for venta in ventas:
    fecha = venta["fecha"]
    ingreso = venta["cantidad"] * venta["precio"]
    
    ingresos_por_dia[fecha] = ingresos_por_dia.get(fecha, 0) + ingreso

print("mis ngresos por día:", ingresos_por_dia)


print("resumen de ventas")
resumen_ventas = {}

for venta in ventas:
    prod = venta["producto"]
    ingreso = venta["cantidad"] * venta["precio"]
    
    if prod not in resumen_ventas:
        resumen_ventas[prod] = {
            "cantidad_total": 0,
            "ingresos_totales": 0,
            "precio_promedio": 0
        }
    
    resumen_ventas[prod]["cantidad_total"] += venta["cantidad"]
    resumen_ventas[prod]["ingresos_totales"] += ingreso

for prod in resumen_ventas:
    total_ingresos = resumen_ventas[prod]["ingresos_totales"]
    total_cantidad = resumen_ventas[prod]["cantidad_total"]
    
    resumen_ventas[prod]["precio_promedio"] = total_ingresos / total_cantidad

print("Resumen de ventas:")
for prod, datos in resumen_ventas.items():
    print(prod, datos)

print("fin de la actividad")