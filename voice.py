import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text) 
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Sorry, the speech service is unavailable.")
            return ""

def handle_command(command):
    if "hello" in command:
        speak("Hello! How can I help you?")
    elif "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")
    elif "date" in command:
        date_today = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {date_today}")
    elif "search for" in command:
        query = command.replace("search for", "").strip()
        speak(f"Searching for {query} on the web.")
        pywhatkit.search(query)
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()
    elif command != "":
        speak("Sorry, I don't understand that command.")

if __name__ == "__main__":
    speak("Voice Assistant is now active.")
    while True:
        user_command = listen()
        handle_command(user_command)

