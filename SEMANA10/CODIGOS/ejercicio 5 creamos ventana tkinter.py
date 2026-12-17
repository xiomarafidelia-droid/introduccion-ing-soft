#IMPORTAMOS LA BIBLIOTECA TKINTER
import tkinter as tk
#CREAMOS LA VENTANA PRINCIPAL
reno=tk.Tk()
#ESTABLECEMOS EL TITULO DE LA VENTANA
reno.title("MI PRIMERA APLICACION")
#ESTABLECEMOS EL ANCHO Y LARGO DE LA VENTANA
reno.geometry("400x250")
#ESTAVKECEMOS EL COLOR DE FONDO 
reno.config(bg="lightblue")
#CREAMOS UNA ETIQUETA CON UN MENSAJE 
titulo=tk.Label(reno ,
                text="BIENVENIDO RODOLFO",
                font=("Arial",16,"bold"),
                bg="lightblue", #FONDO DE COLOR
                fg="darkblue")  #COLOR DE TEXTO

#UBICAMOS LA ETIQUETA EN LA VENTANA
titulo.pack(pady=30)
#CREAMOS LA SEGUNDA ETIQUETA
mensaje=tk.Label(reno,
                 text="Ingenieria de Software - Primer ciclo",
                 font=("Arial Narrow",11),
                 bg="lightblue")
#UBICAMOS LA SEGUNDA ETIQUETA
mensaje.pack(pady=10)
#CREAMOS UNA FUNCION PARA CERRAR LA VENTANA
def salir():
    #CERRAMOS LA APLICACION
    reno.destroy()
#CREAMOS UN BOTON PARA SALIR 
boton=tk.Button(reno,
                text="Salir",
                command=salir,bg="red",
                fg="white",
                font=("Tahoma",11))
#UBICAR EN LA VENTANA -> RENO
boton.pack(pady=20)
#INICIAMOS Y MANTENEMOS LA VENTANA ACTIVA 
reno.mainloop()