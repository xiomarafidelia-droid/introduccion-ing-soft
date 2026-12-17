#EJERCICIO CALCULADORA USANDO MATCH CASE
#Mostraremos las opciones de la calculadora 
print("======CALCULADORA======")
print("1.Sumar")
print("2.Restar")
print("3.Multiplicar")
print("4.Dividir")
#SOLICITAR LA OPCION DEL USUARIO
opcion=int(input("Seleccione una opcion:"))
#SOLICITAR LOS DOS NUMEROS
numero1=float(input("Ingrese el primer numero:"))
numero2=float(input("Ingrese el segundo numero:"))
#QUE HACEMOS,EVALUAR LA OPCION SELECCIONAR?
match opcion:
    #Si selecciona 1,realizamos la suma
    case 1:
        resultado=numero1+numero2
        print("Resultado de la suma:" , resultado)
    #Si seleciona 2 , realizamos la resta  
    case 2:
            resultado=numero1-numero2
            print("Resultado de la resta:" , resultado)
    #Si selecciona 3;realizamos la multiplicacion
    case 3:
            resultado=numero1*numero2
            print("Resultado de la multiplicacion:" , resultado)
    #Si selecciona 4,realizamos la division
    case 4:
            if numero2!=0:
                resultado=numero1/numero2
                print("Resultado de la division:" , resultado)
            else :
                print("ERROR:No se puede dividir entre cero")
           
    #Si el usuario selecciona una opcion incorrecta
    case _:
        print("Opcion no valida")