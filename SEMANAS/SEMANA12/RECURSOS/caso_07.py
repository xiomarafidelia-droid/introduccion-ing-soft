#TABLA DE MULTIPLICAR

#SOLICITAR UN NUMERO AL USUARIO
numero=int(input("Ingrese un numero:"))
#REPETIMOS DESDE 1 HASTA EL 12
for i in range(1,13):
    #MULTIPLICAMOS EL NUMERO POR EL CONTADOR
    resultado=numero*i
    #MOSTRAMOS LA OPERACION Y RESULTADO 
    print(numero,"X",i,"=",resultado)
    #INDICAMOS QUE TERMINO LA TABLA
    print("Tabla de multiplicar finalizada")