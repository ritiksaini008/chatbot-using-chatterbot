import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import pyjokes
import datetime
import webbrowser

engine = pyttsx3.init()

def talk(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    listener = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)

            command = listener.recognize_google(voice)
            command = command.lower()

            print("You said:", command)

            return command

    except:
        return ""

def run_jarvis():

    command = take_command()

    if "play" in command:
        song = command.replace("play", "")
        talk("Playing " + song)
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        talk("Current time is " + time)
        print(time)

    elif "who is" in command:
        person = command.replace("who is", "")
        info = wikipedia.summary(person, 2)

        print(info)

        talk(info)

    elif "joke" in command:
        joke = pyjokes.get_joke()

        print(joke)

        talk(joke)

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        talk("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        talk("Opening YouTube")

    elif "exit" in command:
        talk("Goodbye")
        exit()

    else:
        talk("Please say command again")

while True:
    run_jarvis()