import speech_recognition as sr 
import pyttsx3
import pyjokes
import pywhatkit
import pyautogui
import os 
import wikipedia
from datetime import datetime



listener = sr.Recognizer()
'''hablar = pyttsx3.init()
voces = hablar.getProperty('voices')
hablar.setProperty('voice',voces[0].id)#el idioma de la voz
velocidadVoz=hablar.getProperty('rate')
hablar.setProperty('rate',velocidadVoz-50)#esta es la velocidad para la voz de como habla '''

def escucharIA():
    while True:
        with sr.Microphone() as source:
            print("Escuchando...")
            audio = listener.listen(source, phrase_time_limit=5)#cuanto tiempo tiene para seguir esuchando
            try:
                print('Reconociendo.....')
                text = listener.recognize_google(audio, language='es-US').lower()
                break
            except Exception as e:
                print('No te entendi')
                HablarIA('No te entendi, lo vuelves a intentar')
    return text
    
                
def HablarIA(texto):
    print(texto)
    engine = pyttsx3.init()  # 🔥 reiniciar motor cada vez
    voces = engine.getProperty('voices')
    engine.setProperty('voice', voces[0].id)
    
    velocidadVoz = engine.getProperty('rate')
    engine.setProperty('rate', velocidadVoz - 50)
    
    engine.say(texto)
    engine.runAndWait()

def DecirChiste():
    chiste = pyjokes.get_joke(language='es',category='neutral')
    HablarIA(chiste)
    
def BuscarYoutube(comando):
    #buscar= comando.replace('buscar en youtube','').strip()
    op = comando.find('youtube')
    buscar = comando[op+8:]
    print(buscar)
    pywhatkit.playonyt(buscar)
    
def BuscarGoogle(comando):
    buscar=''
    buscar=('google')
    op = comando.find('google')
    buscar = comando[op+7:]
    print (buscar)
    pywhatkit.search(buscar)

def Buscarwiki (comando):
    wikipedia.set_lang('es')
    op= comando.find('wikipedia')
    buscar= comando[op+10:]
    print(buscar)
    resultado = wikipedia.summary(buscar,sentences=3)
    HablarIA(resultado)

def DecirHora (comando):
    print(f"la hora es {datetime.now().strftime('%H:%M')}")
    HablarIA(f"la hora es {datetime.now().strftime('%H:%M')}") 
    

def DecirFecha (comando):
    print(f"la fecha es {datetime.now().date()}")
    HablarIA(f"la fecha es {datetime.now().date()}") 
    
def CapturarPantalla(comando):
    HablarIA('CapturarPantalla y para continuar debes cerrar la ventana ')
    captura= pyautogui.screenshot()
    nombre = 'C://Users/josea/OneDrive/Escritorio/Capturasdepantalla'+datetime.now().strftime('%M')+'.jpg'
    captura.save (nombre)
    '''img= cv2.imread(nombre)
    cv2.namedWindow("Captura",cv2.WINDOW_NORMAL)
    cv2.imshow("Captura",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()'''
    
HablarIA('Hola Armando, estoy lista. ¿Qué necesitas?')
while True:
    comando= None
    comando = escucharIA()
    print(comando)
    if  'chiste' in  comando :
        DecirChiste()
    if 'youtube' in comando:
        BuscarYoutube(comando)
        break
    if 'google' in comando:
        BuscarGoogle(comando)
        break
    if 'wikipedia' in comando:
        Buscarwiki(comando)
        break
    if 'la hora' in comando:
        DecirHora(comando)
        
    if 'la fecha' in comando:
        DecirFecha(comando)
    
    if 'pantalla' in comando:
        CapturarPantalla(comando)
        
        
        
    #HablarIA(comando)
    if 'salir' in comando :
        HablarIA('Hasta la vista')
        break
    