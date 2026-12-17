#==================================================
#ejercicio 4: sistema de ventas
#==================================================
#solicitamos el nombre del producto
producto=input("ingrese el producto de tu elección: ")
#solicitamos el precio unitario
precio=float(input("ingrese el precio: "))
#solicitamos la cantidad de unidades
cantidad=int(input("ingrese la cantidad: "))
#calculamos el subtotal de la compra
subtotal=precio*cantidad
#calculamos el IGV de 18%
igv=subtotal*0.18
#CALCULAMOS EL TOTAL DE LA COMPRA
total=subtotal+igv
#mostramos los datos de la compra
print("==================================================")
#mostramos el nombre del producto
print("producto: ", producto)
#mostramos el precio del producto
print("precio: S/", precio)
#mostramos la cantidad
print("cantidad: ",cantidad)
#mostramos el subtotal 
print("subtotal: ",round(subtotal,2))
#mostramos el igv
print("IGV: ",round(igv,2))
#mostramos el total
print("el total es: ",round(total,2))
#mostramos una linea final
print("==================================================")
