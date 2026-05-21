import cv2
import mediapipe as mp
import numpy as np 
import math 

mp_holistic = mp.solutions.holistic
mp_trazo = mp.solutions.drawing_utils
mp_trazo_stilos=mp.solutions.drawing_styles

def contarDedos():
    camara = cv2.VideoCapture(0)
    holistic = mp_holistic.Holistic(min_detection_confidence=0.5,
                                    min_tracking_confidence=0.5)
    while True:
        r,frame = camara.read()
        if not r:
            break
        frame = cv2.flip(frame,1)
        
        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        
        resultado = holistic.process(rgb)
        
        #mano izquierda
        mp_trazo.draw_landmarks(frame,
                                resultado.left_hand_landmarks,
                                mp_holistic.HAND_CONNECTIONS)
        
        mp_trazo.draw_landmarks(frame,
                                resultado.right_hand_landmarks,
                                mp_holistic.HAND_CONNECTIONS)
        if resultado.left_hand_landmarks or  resultado.right_hand_landmarks:
            dedos=0
            if resultado.left_hand_landmarks:
                dedos += contar(resultado.left_hand_landmarks)
                
            if resultado.right_hand_landmarks:
                dedos += contar(resultado.right_hand_landmarks)
            cv2.putText(frame,f"Dedos:{dedos}",(100,100),cv2.FONT_HERSHEY_SIMPLEX,
            3,(0,255,0),3)
            
        cv2.imshow("frame",frame)
        key = cv2.waitKey(1)
        if key == ord('a'):
            break
    camara.release()
    cv2.destroyAllWindows()
def contar(hand_landmarks):
    dedos_indices = [8,12,16,20]
    
    muñeca = hand_landmarks[0]
    
    dedoscontar = 0
    
    pulgar= calcularDistancia(hand_landmarks[4],muñeca)
    if pulgar > 0.25:
        dedoscontar += 1 
    for dedo in  dedos_indices:
        dedos_landmarks= hand_landmarks[dedo]
        distancia = calcularDistancia(dedo,muñeca)
        if distancia > 0.3:
            dedoscontar += 1 
    return dedoscontar
    
    
def calcularDistancia(puntoDedo,puntoMuñeca):
    x1,y1,z1 = puntoDedo.x,puntoDedo.y,puntoDedo.z
    x2,y2,z2 = puntoMuñeca.x,puntoMuñeca.y,puntoMuñeca.z
    distancia=math.sqrt((x2 - x1)**2 + (y2-y1)**2 + (z2-z1)**2)    
    

 
if __name__ =='__main__':
    contarDedos()