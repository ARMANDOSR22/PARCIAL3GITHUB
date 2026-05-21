import cv2
import pytesseract



pytesseract.pytesseract.tesseract_cmd= r"C:\Program Files\Tesseract-OCR\tesseract.exe"

texto = cv2.imread("imagen.png")
gris = cv2.cvtColor(texto,cv2.COLOR_BGR2GRAY)
salida=pytesseract.image_to_string(gris)
print(salida)

import cv2
import pytesseract
import pyttsx3

 

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

texto = cv2.imread("imagen.png")
gris = cv2.cvtColor(texto,cv2.COLOR_BGR2GRAY)
salida = pytesseract.image_to_string(gris)
print(salida)

voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate', 150)
voz.setProperty('volume',1)
voz.setProperty('voice',voces[0].id)
voz.say(salida)
voz.runAndWait()