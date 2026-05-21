# -*- coding: utf-8 -*-
"""
Created on Thu Mar  5 07:56:44 2026

@author: migue
"""
#grabamos lo que se vera en la camara

import pyttsx3
import cv2
import datetime

hoy = datetime.datetime.second
voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate',100)
voz.setProperty('volume',1)
voz.setProperty('voice', voces[0].id)
voz.say("Grabacion Iniciada")
camara = cv2.VideoCapture(0)
salida = cv2.VideoWriter('video'+str(hoy)+'.avi',
                         cv2.VideoWriter_fourcc(*'XVID'), #Grabar lo de la camara
                         20.0,(640,480))
while(camara.isOpened()):
    f, frame = camara.read()
    if f == True:
       # voz.say("Grabacion Iniciada")
        frame = cv2.flip(frame, 1) # camniar el espejo de la camara
        cv2.imshow("Frame", frame)
        salida.write(frame) #Guardar lo que se grabo
        key = cv2.waitKey(1)
        if key == ord('a'):
            voz.say("Grabacion Terminada")
            voz.runAndWait()
            break
    else:
        break
camara.release()
salida.release()
cv2.destroyAllWindows()
'''# -*- coding: utf-8 -*-
"""
Created on Thu Mar  5 07:56:44 2026
@author: migue
"""
# Comentario de cabecera generado automáticamente por el editor

# grabamos lo que se vera en la camara

import pyttsx3
# Librería para convertir texto a voz (Text To Speech)

import cv2
# Librería OpenCV para capturar video y procesar imágenes

import datetime
# Librería para trabajar con fecha y hora

hoy = datetime.datetime.second
# Obtiene los segundos actuales del sistema
# Se usa para agregar ese número al nombre del archivo de video

voz = pyttsx3.init()
# Inicializa el motor de voz

voces = voz.getProperty('voices')
# Obtiene la lista de voces disponibles en el sistema

voz.setProperty('rate',100)
# Configura la velocidad de la voz (100 = velocidad lenta)

voz.setProperty('volume',1)
# Configura el volumen de la voz (1 = volumen máximo)

voz.setProperty('voice', voces[1].id)
# Selecciona la voz número 1 de la lista (normalmente voz femenina)

voz.say("Grabacion Iniciada")
# El sistema dice "Grabación iniciada"

camara = cv2.VideoCapture(0)
# Activa la cámara web
# 0 indica la cámara principal del equipo

salida = cv2.VideoWriter(
    'video'+str(hoy)+'.avi',
    cv2.VideoWriter_fourcc(*'XVID'),
    20.0,
    (640,480)
)
# Crea un archivo de video donde se guardará la grabación
# 'video+segundos.avi' será el nombre del archivo
# XVID es el códec de compresión
# 20.0 son los frames por segundo
# (640,480) es la resolución del video

while(camara.isOpened()):
# Bucle que se ejecuta mientras la cámara esté abierta

    f, frame = camara.read()
    # Lee un frame (imagen) de la cámara
    # f indica si la captura fue exitosa

    if f == True:
    # Si el frame se capturó correctamente

        # voz.say("Grabacion Iniciada")
        # Esta línea está comentada (no se ejecuta)

        frame = cv2.flip(frame, 1)
        # Invierte la imagen horizontalmente
        # Esto hace efecto espejo (como una cámara frontal)

        cv2.imshow("Frame", frame)
        # Muestra el video en una ventana llamada "Frame"

        salida.write(frame)
        # Guarda el frame capturado dentro del archivo de video

        key = cv2.waitKey(1)
        # Espera 1 milisegundo para detectar si se presiona una tecla

        if key == ord('a'):
        # Si el usuario presiona la tecla "a"

            voz.say("Grabacion Terminada")
            # El sistema dice "Grabación terminada"

            voz.runAndWait()
            # Ejecuta el mensaje de voz

            break
            # Sale del bucle y termina la grabación

    else:
        break
        # Si no se pudo capturar el frame se detiene el programa

camara.release()
# Libera la cámara para que otros programas puedan usarla

salida.release()
# Cierra el archivo de video guardado

cv2.destroyAllWindows()
# Cierra todas las ventanas de OpenCV'''