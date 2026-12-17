# IMPORTAR TKINTER
import tkinter as Tk
# IMPORTAMOS MESSAGEBOX PARA VISUALIZAR MENSAJES
from tkinter import messagebox
# =========================================
# FUNCION PARA CALCULAR PROMEDIO
# =========================================
def calcular_promedio():
    # OBTENER EL NOMBRE DEL ESTUDIANTE
    nombre = entrada_nombre.get().strip()

    # COMPROBAMOS QUE EL NOMBRE NO ESTE VACIO
    if nombre == "":
        messagebox.showwarning(
            "Advertencia",
            "Ingrese el nombre del estudiante"
        )
        return

    # CREAMOS UNA LISTA PARA ALMACENAR LAS NOTAS
    notas = []

    # RECORREMOS LOS TRES CAMPOS DE NOTAS
    for campo in campos_notas:
        # INTENTAREMOS CONVERTIR EL DATO A DECIMAL
        try:
            nota = float(campo.get())

        # SI EL DATO NO ES NUMERO, MOSTRAR ERROR
        except ValueError:
            messagebox.showerror(
                "ERROR",
                "Ingresar solamente numeros en las notas"
            )
            return

        # VALIDAR QUE LAS NOTAS ESTEN ENTRE 0 Y 20
        if nota < 0 or nota > 20:
            messagebox.showerror(
                "ERROR",
                "Las notas deben estar entre 0 y 20"
            )
            return

        # INGRESAMOS LAS NOTAS A NUESTRA LISTA
        notas.append(nota)

    # INICIALIZAMOS LA VARIABLE
    suma = 0

    # RECORREMOS TODAS LAS NOTAS INGRESADAS
    for nota in notas:
        # CALCULAMOS LA SUMA DE LAS NOTAS
        suma = suma + nota

    # CALCULAMOS EL PROMEDIO
    promedio = suma / len(notas)

    # EVALUAMOS SI EL ESTUDIANTE APROBO
    if promedio >= 11:
        # GUARDAREMOS EL ESTADO DE APROBADO
        estado = "APROBADO"
    else:
        # GUARDAREMOS EL ESTADO DE DESAPROBADO
        estado = "DESAPROBADO"

    # MOSTRAMOS EL RESULTADO
    resultado.config(
        text=f"Estudiante: {nombre}\n"
             f"Promedio: {promedio:.2f}\n"
             f"Estado: {estado}"
    )


# =========================================
# FUNCION PARA LIMPIAR CAMPO
# =========================================
def limpiar_campo():
    # BORRAMOS EL NOMBRE DEL ESTUDIANTE
    entrada_nombre.delete(0, Tk.END)

    # RECORREMOS LOS CAMPOS DE NOTAS
    for campo in campos_notas:
        # BORRAMOS EL CONTENIDO DE CADA CAMPO
        campo.delete(0, Tk.END)

    # LIMPIAMOS EL RESULTADO ANTERIOR
    resultado.config(text="")

    # COLOCAMOS EL CURSOR EN EL NOMBRE
    entrada_nombre.focus()


# =========================================
# CREACION DE LA VENTANA PRINCIPAL
# =========================================
# CREAMOS VENTANA
ventana = Tk.Tk()
# ESTABLECEMOS TITULO
ventana.title("Sistema de Notas")
# DEFINIMOS TAMAÑO DE LA VENTANA
ventana.geometry("420x480")
# EVITAMOS QUE EL TAMAÑO DE LA VENTANA SUFRA VARIACIONES
ventana.resizable(False, False)


# =========================================
# TITULO DEL SISTEMA
# =========================================
# CREAMOS UN TITULO PARA LA APLICACION
titulo = Tk.Label(
    ventana,
    text="Sistema de Notas",
    font=("Arial", 18, "bold")
)
# UBICAR EL TITULO EN LA VENTANA
titulo.pack(pady=15)


# =========================================
# CAMPO PARA EL NOMBRE
# =========================================
# CREAMOS ETIQUETA DEL NOMBRE
etiqueta_nombre = Tk.Label(
    ventana,
    text="Nombre del estudiante",
    font=("Arial", 11)
)
# MOSTRAMOS LA ETIQUETA
etiqueta_nombre.pack()
# CREAMOS LA CAJA DE TEXTO DEL NOMBRE
entrada_nombre = Tk.Entry(
    ventana,
    width=15,
    font=("Arial", 11)
)
# UBICAMOS LA CAJA DE TEXTO
entrada_nombre.pack(pady=5)


# =========================================
# CAMPO PARA INGRESAR LAS NOTAS
# =========================================
# CREAMOS UNA LISTA PARA ALMACENAR LAS CAJAS
campos_notas = []

# REPETIMOS TRES VECES PARA CREAR TRES CAMPOS
for i in range(1, 4):

    # CREAMOS UNA ETIQUETA PARA CADA NOTA
    etiqueta = Tk.Label(
        ventana,
        text=f"NOTA {i}",
        font=("Arial", 11)
    )

    # MOSTRAMOS LAS ETIQUETAS
    etiqueta.pack()

    # CREAMOS UNA CAJA DE TEXTO
    campo = Tk.Entry(
        ventana,
        width=20,
        font=("Arial", 11)
    )

    # UBICAMOS LA CAJA DE TEXTO
    campo.pack(pady=5)

    # GUARDAMOS LA CAJA EN NUESTRA LISTA
    campos_notas.append(campo)


# =========================================
# BOTON PARA CALCULAR
# =========================================
# CREAMOS EL BOTON PARA CALCULAR
boton_calcular = Tk.Button(
    ventana,
    text="Calcular Promedio",
    command=calcular_promedio,
    font=("Arial", 11, "bold"),
    width=25
)

# UBICAMOS EL BOTON
boton_calcular.pack(pady=22)


# =========================================
# BOTON PARA LIMPIAR
# =========================================
boton_limpiar = Tk.Button(
    ventana,
    text="Limpiar",
    command=limpiar_campo,
    font=("Arial", 11),
    width=20
)

# UBICAMOS EL BOTON
boton_limpiar.pack(pady=5)


# =========================================
# AREA PARA MOSTRAR EL RESULTADO
# =========================================
# CREAMOS UNA ETIQUETA PARA MOSTRAR LOS RESULTADOS
resultado = Tk.Label(
    ventana,
    text="",
    font=("Arial", 12, "bold"),
    justify="center"
)

# UBICAMOS EL RESULTADO
resultado.pack(pady=15)


# =========================================
# EJECUTAR LA APLICACION
# =========================================
# MANTENEMOS VENTANA ABIERTA

ventana.mainloop()