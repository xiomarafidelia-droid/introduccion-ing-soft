# DECLARAR VARIABLES Y ASIGNAR UN TIPO DE DATO
Cantidad_videos = int(input("Ingrese una cantidad de videos: "))
Tamaño_video = float(input("Ingrese el tamaño de cada video en MB : "))

Cantidad_documentos = int(input("Ingrese una cantidad de documentos: "))
Tamaño_documento = float(input("Ingrese el tamaño de cada documento en MB: "))

Cantidad_programas = int(input("Ingrese una cantidad de programas: "))
Tamaño_programa = float(input("Ingrese el tamaño de cada programa en GB: "))

# REALIZAR EL PROCESO O CALCULO MATEMATICO
Consumo_videos = Cantidad_videos * Tamaño_video
Consumo_documentos = Cantidad_documentos * Tamaño_documento
Consumo_programas = Cantidad_programas * Tamaño_programa

# CALCULAR EL CONSUMO TOTAL
Consumo_total = (Consumo_videos + Consumo_documentos)/1000 + Consumo_programas

# RESULTADOS
print("#### CONSUMO DE INTERNET ####")
print("Consumo de video:", round(Consumo_videos, 2), "MB")
print("Consumo de documento:", round(Consumo_documentos, 2), "MB")
print("Consumo de programa:", round(Consumo_programas, 2), "GB")
print("Consumo total:", round(Consumo_total, 2), "GB")
