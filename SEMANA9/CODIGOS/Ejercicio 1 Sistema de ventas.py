# DECLARAR VARIABLES Y ASIGNAR UN TIPO DE DATO
Cantidad_teclados = int(input("Ingrese una cantidad de teclados: "))
Precio_teclado = float(input("Ingrese el precio:$/"))

Cantidad_mouse = int(input("Ingrese una cantidad de mouse: "))
Precio_mouse = float(input("Ingrese el precio:$/"))

Cantidad_monitor = int(input("Ingrese una cantidad de monitores: "))
Precio_monitor = float(input("Ingrese el precio:$/"))


# REALIZAR EL PROCESO O CALCULO MATEMATICO
Subtotal_teclado = Cantidad_teclados * Precio_teclado
Subtotal_mouse = Cantidad_mouse * Precio_mouse
Subtotal_monitor = Cantidad_monitor * Precio_monitor

# SUBTOTAL DE VENTAS
Subtotal = Subtotal_teclado + Subtotal_mouse + Subtotal_monitor

# CALCULAR EL IGV DE 18%
IGV = Subtotal * 0.18

# CALCULAR EL TOTAL
Total = Subtotal + IGV

# RESULTADOS
print("#### SISTEMA DE VENTAS ####")
print("Subtotal de teclados: S/", round(Subtotal_teclado, 2))
print("Subtotal de mouse: S/", round(Subtotal_mouse, 2))
print("Subtotal de monitor: S/", round(Subtotal_monitor, 2))
print("Subtotal de venta: S/", round(Subtotal, 2))
print("IGV (18%): S/", round(IGV, 2))
print("Total de ventas: S/", round(Total, 2))