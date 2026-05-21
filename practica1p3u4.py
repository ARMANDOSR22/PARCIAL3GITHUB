import cv2
import face_recognition
import pyttsx3

def HablarIA(texto):
    print(texto)
    engine = pyttsx3.init()  # 🔥 reiniciar motor cada vez
    voces = engine.getProperty('voices')
    engine.setProperty('voice', voces[0].id)  
    velocidadVoz = engine.getProperty('rate')
    engine.setProperty('rate', velocidadVoz - 50)
    engine.say(texto)
    engine.runAndWait()

caras= []
nombres = []

persona1= face_recognition.load_image_file('FOX.jpg')
persona2= face_recognition.load_image_file('jennifer.jpg')

if face_recognition.face_encodings(persona1):
    persona1encontrada= face_recognition.face_encodings(persona1)[0]
    caras.append(persona1encontrada)
    nombres.append('Megan Fox')
        
if face_recognition.face_encodings(persona2):
    persona2encontrada= face_recognition.face_encodings(persona2)[0]
    caras.append(persona2encontrada)
    nombres.append('Jason statham')
    
camara = cv2.VideoCapture(0)

while(camara.isOpened()):
    f, frame = camara.read()
    if f == True:
        frame = cv2.flip(frame, 1) 
        cv2.imshow("Frame", frame)
        carasEncontradas = face_recognition.face_locations(frame)
        caras_codes_frame = face_recognition.face_encodings(frame,carasEncontradas)
        for(arriba,derecha,abajo,izquierda),caras_codes in zip(carasEncontradas,caras_codes_frame):
            puntos = face_recognition.compare_faces(caras, caras_codes)
            nombre = "sin nombre"
            if True in puntos:
                primerPunto= puntos.index(True)
                nombre = nombres[primerPunto]
            cv2.rectangle(frame,(izquierda,arriba),(derecha,abajo),(0,255,0),22)
            HablarIA(f'El nombre de la persona encontrada es{nombre}')
                
        key = cv2.waitKey(1)
        if key == ord('a'):
            break
        
    else:
        break
   
   
camara.release()
cv2.destroyAllWindows()