import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia
#Voice
id1= r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_DAVID_11.0'


# Escuchar nuestro microfono y devolver el audio transformado a texto
def transformar_audio_a_texto():

    #almacenar el recognizer en variable
    r = sr.Recognizer()

    #configurar el microfono
    with sr.Microphone() as Origen:

        #tiempo de espera
        r.non_speaking_duration = 0.5
        r.pause_threshold = 0.8

        #informar que comenzo la grabacion
        print('You can talk now')

        #Guardar lo que escuche como audio
        audio = r.listen(Origen)

        try:
            #buscar en google
            pedido = r.recognize_google(audio, language='en-US')
            #prueba de lo que pudo entender
            print('You said: '+ pedido)
            #devolver pedido
            return pedido

        #en caso que no comprenda el audio
        except sr.UnknownValueError:
            #prueba de que no comprendio el audio
            print('Talk again please, i did understand you')
            #Devolver error
            return'Im still waiting'

        #en caso de no resolver el pedido
        except sr.RequestError:
            #prueba de que no comprendio el audio
            print('Talk again please, i didnt understand you')
            #Devolver error
            return'Im still waiting'

        #Error inesperado
        except:
            #prueba de que no comprendio el audio
            print('Something went wrong')
            #Devolver error
            return'im still waiting'


#funcion para que el asistente pueda ser escuchado
def hablar(mensaje):
    #encender pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('voice',id1)

    #pronunciar meensaje
    engine.say(mensaje)
    engine.runAndWait()

def pedirdia():
    dia = datetime.date.today()
    dia_semana = dia.weekday()


    calendar = {0: 'Monday',
                1: 'Tuesday',
                2: 'Wednesday',
                3: 'Thursday',
                4: 'Friday',
                5: 'Saturday',
                6: 'Sunday'}
    hablar(f'today is {calendar[dia_semana]}')

def pedirhora():
    hour = datetime.datetime.now()
    hour = f'Now is {hour.hour}, with {hour.minute} minutes'


    hablar(hour)

def saludoinicial():
    hour = datetime.datetime.now()
    if hour.hour < 6 or hour.hour >= 20:
        moment = "Good night"
    elif 6 <= hour.hour < 13:
        moment = "Good morning"
    else:
        moment = "Good afternoon"

    hablar(f'{moment}, I am David, your personal assistant.')
    hablar("I hope you are having a nice day. please, tell me, in what can i help you?")


def pedircosas():
    saludoinicial()
    comenzar = True
    while comenzar:
        pedido = transformar_audio_a_texto()
        if pedido == 'Im still waiting':
            continue
        pedido = pedido.lower()
        if 'Open Youtube' in pedido:
            hablar('Of course, im opening Youtube right now')
            webbrowser.open('https://www.youtube.com/')
            continue
        elif 'Open Google' in pedido:
            hablar('Ok, im in it')
            webbrowser.open('https://www.google.com/')
            continue
        elif 'What day is today' in pedido:
            pedirdia()
            continue
        elif 'What hour is' in pedido:
            pedirhora()
            continue

        elif 'look in wikipedia' in pedido:
            hablar('Looking in wikipedia about that')
            pedido = pedido.replace('look in wikipedia','')
            wikipedia.set_lang('en')
            resultado = wikipedia.summary(pedido,sentences = 1)
            hablar('Wikipedia say:')
            hablar(resultado)
            continue
        elif 'search in internet' in pedido:
            hablar('Ok, Gimme a second')
            pedido = pedido.replace('search in internet','')

            pywhatkit.search(pedido)
            hablar('I find this in internet')
            continue
        elif 'Tell me a joke' in pedido:
            hablar(pyjokes.get_joke('en'))
            continue
        elif 'tell me the price in the stock' in pedido:
            accion = pedido.split('of')[-1].strip()
            cartera = {'apple' : 'AAPL',
                       'amazon' : 'AMZN',
                       'google' : 'GOOGL'}
            try:
                accion_buscada = cartera[accion]
                accion_buscada = yf.Ticker(accion_buscada)
                precio_actual = accion_buscada.info['regularMarketPrice']
                hablar(f'I find it, the price of {accion} is {precio_actual}')
                continue
            except:
                hablar('Sorry but i couldnt find it')
                continue

        elif 'goodbye' in pedido:
            hablar('Ok jorge, see you later')
            break


#-------------------------------------------------------
pedircosas()