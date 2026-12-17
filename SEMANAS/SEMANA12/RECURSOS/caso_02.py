#Solicitar un numero al usuario
numero=float(input("Ingrese un numero:"))
#Comprobadmos si el numeo ingresado es mayor que cero
if numero > 0:
    #Visualizar condicion verdadera               #SI
    print("El numero es POSITIVO")
#Ahora comprobamos si el numero es menor que cero
elif numero < 0:
    #Si la codicion cumple entonces el numero es negativo           #SINO
    print("El numero es NEGATIVO")
#Si la primera condicion no cumple y la segunda tampoco entonces la tercera debera cumplir
else:
    #Si no es positivo y ni negativo es cero              #NO
    print("El numero es 0")