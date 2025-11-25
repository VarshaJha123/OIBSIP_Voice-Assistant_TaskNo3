
#Project Name: Voice Assistant Using Python
#Created by: Varsha Jha
#Intership: Oasis Infobyte

print("WELCOME TO VOICE ASSISTANT")
import speech_recognition as sr
import pyttsx3
import datetime

# Function to speak text aloud
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# Function to listen to user voice and convert it into text
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
    except:
        print("Sorry, I didn't hear properly.")
        return ""

    return command.lower()

# Main program
while True:
    query = listen()

    if "hello" in query:
        speak("Hello! How can I help you?")
    
    elif "time" in query:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    elif "stop" in query or "exit" in query:
        speak("Okay, stopping now. Goodbye!")
        break
