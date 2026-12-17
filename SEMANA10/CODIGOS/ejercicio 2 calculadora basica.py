# SOLICITAR EL PRIMER NUMERO Y DE EHI EL SEGUNDO NUMERO AL USUARIO
Numero1 = float(input("Ingrese primer numero: "))
Numero2 = float(input("Ingrese segundo numero: "))

# REALIZAR LAS OPERACIONES BASICAS : + - * /
Suma=Numero1+Numero2
Resta=Numero1-Numero2
Multiplicacion=Numero1*Numero2
#REALIZAR LA DIVISION
#LO PRIMERO ES VERIFICAR QUE EL SEGUNDO NUMERO NO SEA CERO
if Numero2 != 0:
    #REALIZAMOS LA DIVISION
    Division=Numero1/Numero2
#MOSTRAMOS LOS RESULTADOS 
print("===============================================")
#VISUALIZAMOS LOS RESULTADOS DE LAS OPERACIONES BASICAS 
print("La suma es:",Suma)
print("La resta es:",Resta)
print("La multiplicacion es:",Multiplicacion)
#VERIFICAMOS SI SE PUEDE DIVIDIR
if Numero2 != 0:
    #MOSTRAMOS RESULADO DE DIVISION
    print("La division es:",Division)
#EN CASO QUE EL SEGUDNO NUMERO ES CERO
else:
    #MOSTRAMOS UN MENJASE DE ADVERTENCIA 
    print("No se puede dividir entre cero")
#FINALIZAMOS EL PROGRAMA 
print("===============================================")