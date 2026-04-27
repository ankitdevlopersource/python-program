import speech_recognition as sr
import webbrowser
import pyttsx3
# import mucislibrary
# # import requests
# # import json

recognizer = sr.Recognizer()
engine = pyttsx3.init()
# newsapi = "d093053d72bc4024998159804e0e67d"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open fecebook" in c.lower():
        webbrowser.open("https://fecebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    # elif c.lower().startswith("play"):
    #     song = c.lower().split("")[1]
    #     link = mucislibrary.music[song]
    #     webbrowser.open(link)

if __name__  == "__main__":
    speak("Hey sir how may I help you")
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()

        print("recognize...")
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source, timeout=5, phrase_time_limit=4)

        try:
            command = r.recognize_google(audio)
            if(command.lower() == "Hello"):
                speak("ya")
                # listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))