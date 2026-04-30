import os
import shutil
import datetime
import getpass
from tkinter import Tk, filedialog

usuario = getpass.getuser()
#Ruta donde estan los archivos y carpetas a ordenar

#ruta = input("Ingrese la ruta donde se encuentran los archivos y carpetas a ordenar: ")
ventana = Tk()
ventana.withdraw()
ruta = filedialog.askdirectory(title="Seleccione la carpeta con los archivos a ordenar")

#Crear carpetas en destino si no existen

#carpetas = ["Imagenes", "Videos", "Musica", "Otros", "PDF", "Word", "Excel", "PowerPoint"]
extencion = {
    ".jpg":"Imagenes",
    ".png":"Imagenes", 
    ".mp4":"Videos", 
    ".mp3":"Musica", 
    ".pdf":"PDF",
    ".docx":"Word",
    ".xlsx":"Excel",
    ".pptx":"PowerPoint",
    "otros":"Otros"
}

for carpeta in set(extencion.values()):
    ruta_Carpeta=os.path.join(ruta, carpeta)
    if not os.path.exists(ruta_Carpeta):
        os.makedirs(ruta_Carpeta)

for archivo in os.listdir(ruta):
    if archivo == "log.txt":
        continue
    ruta_Archivo=os.path.join(ruta, archivo)
    if os.path.isfile(ruta_Archivo):
        ext = os.path.splitext(archivo)[1].lower()
        print(extencion[ext])
        if ext in extencion:
            shutil.move(ruta_Archivo, os.path.join(ruta, extencion[ext], archivo))
            with open(os.path.join(ruta, "log.txt"), "a", encoding="utf-8") as log_file:
                log_file.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Usuario: {usuario} - {archivo} movido a {extencion[ext]} -> {ruta_Archivo}\n")
        