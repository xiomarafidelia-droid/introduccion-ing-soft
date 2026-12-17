# CALCULAR EL AREA DE UN TRIANGULO, CIRCULO Y CUADRADO - FORMA 2
# DECLARAR VARIABLES Y ASIGNAR UN TIPO DE DATO
b = int(input("Ingrese un valor para la base: "))
h = int(input("Ingrese un valor para la altura: "))
l = int(input("Ingrese un valor para el lado del cuadrado: "))
r = float(input("Ingrese un valor para el radio del circulo: "))
pi = 3.1416

# REALIZAR EL PROCESO O CALCULO MATEMATICO
AT = (b * h) / 2
AC = pi * r * r
AO = l * l

# RESULTADO
print("El area del triangulo es:", AT, "\n",
      "El area del circulo es:", f"{AC:.2f}", "\n",
      "El area del cuadrado es:", AO)