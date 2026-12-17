# MOSTRAR UN MENU DE OPERACIONES USANDO WHILE
# CREAMOS UNA VARIABLE PARA CONTROLAR EL MENU
opcion = 0
# MIENTRAS QUE EL USUARIO NO SELECCIONE SALIR
while opcion != 3:
    # MOSTRAMOS LAS OPCIONES DISPONIBLES
    print("/===== 📋 MENU =====/")
    print("1. 👋 Saludar")
    print("2. 💬 Mostrar un mensaje")
    print("3. 🚪 Salir")

    # SOLICITAR UNA OPCION
    opcion = int(input(" Seleccione una opción: "))
    # EVALUAMOS LA OPCION SELECCIONADA
    if opcion == 1:
        # EJECUTAMOS LA OPCION DE SALUDO
        print("¡Hola! Bienvenido a tu curso favorito. ")
        
    elif opcion == 2:
        # EJECUTAMOS LA OPCION DE MENSAJE
        print("¡Estamos aprendiendo Python!")

    elif opcion == 3:
        # MOSTRAMOS UN MENSAJE DE SALIDA
        print("Gracias totales")

    else:
        # INFORMAMOS SI LA OPCION NO EXISTE
        print("Opción incorrecta.")
# EL PROGRAMA TERMINA CUANDO LA OPCION ES IGUAL A 3