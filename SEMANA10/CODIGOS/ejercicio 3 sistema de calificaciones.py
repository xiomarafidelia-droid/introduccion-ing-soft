# SOLICITAMOS LA PRIMERA , SEGUNDA Y TERCENA NOTA
Nota1 = float(input("Ingrese primera nota: "))
Nota2 = float(input("Ingrese segunda nota: "))
Nota3 = float(input("Ingrese tercera nota: "))
#CALCULAR EL PROMEDIO DE LAS 3 NOTAS 
Promedio=(Nota1+Nota2+Nota3)/3     #PUEDE SER UN NUMERO LARGO
#MOSTRAMOS EL PROMEDIO OBTENIDO
print("El promedio es:",round(Promedio,2))
#VERIFICAMOS EL PROMEDIO SEA APROBATORIO
if Promedio >= 11:
    #MOSTRAR MENSAJE DE APROBADO
    print("ESTADO:APROBADO")
#SI EL PROMEDIO ES MENOR QUE 11
else:
    #MOSTRAR MENSAJE DE DESAPROBADO
    print("ESTADO:DESAPROBADO")
#FINALIZAMOS EL MENSAJE 