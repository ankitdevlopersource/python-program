import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import mucislibrary

recognizer = sr.Recognizer()
engine = pyttsx3.init()
# newsapi = "d093053d72bc4024998159804e0e67d"

def speak(text):
    engine.say(text)
    engine.runAndWait()

if __name__  == "__main__":
    speak("Hey sir how may I help you")
    speak("Initializing Jarvis....")
    # Listen for the wake word "Jarvis"
    # obtain audio from the microphone
    r = sr.Recognizer()
    print("recognize...")
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen (source)
    # while True:
    try:
        command = r.recognize_s(audio)
        print(command)
        # print("sphinx thinks you said" * r.recognize_sphinx(audio))
    except sr.UnknownValueError:
        print("sphinx could not understand audio")
    except sr.RequestErrorvas as e:
        print("sphinx error; {0}".format(e))   