import os
import shutil

#Ruta donde estan los archivos y carpetas a ordenar

ruta = input("Ingrese la ruta donde se encuentran los archivos y carpetas a ordenar: ")
#Crear carpetas en destino si no existen

carpetas = ["Imagenes", "Videos", "Musica", "Otros", "PDF", "Word", "Excel", "PowerPoint"]

for carpeta in carpetas:
    ruta_Carpeta=os.path.join(ruta, carpeta)
    if not os.path.exists(ruta_Carpeta):
        os.makedirs(ruta_Carpeta)

for archivo in os.listdir(ruta):
    ruta_Archivo=os.path.join(ruta, archivo)
    if os.path.isfile(ruta_Archivo):
        extension = os.path.splitext(archivo)[1].lower()
        if extension in [".jpg", ".jpeg", ".png", ".gif"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Imagenes", archivo))
        elif extension in [".mp4", ".avi", ".mkv"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Videos", archivo))
        elif extension in [".mp3", ".wav"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Musica", archivo))
        elif extension in [".pdf"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "PDF", archivo))
        elif extension in [".docx"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Word", archivo))
        elif extension in [".xlsx"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Excel", archivo))
        elif extension in [".pptx"]:
            shutil.move(ruta_Archivo, os.path.join(ruta, "PowerPoint", archivo))
        else:
            shutil.move(ruta_Archivo, os.path.join(ruta, "Otros", archivo))