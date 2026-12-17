#======================================================
#CASO 6: Calcular la suma de 10 números utilizando for
#======================================================

#Crear una variable para acumular
suma=0
#Repetir el proceso 10 veces
for i in range (1,11): #Rango más uno
    #Solicitar un número al usuario
    numero=float(input(f"Ingrese el número {i}: ")) #f de formato
    #Sumar el número ingresado con el acumulador
    suma=suma+numero
#Mostrar el resultado final
print("===========================")
print("La suma total es: ", suma)
print("===========================")