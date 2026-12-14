
import speech_recognition as sr
import pyttsx3
from datetime import datetime

# Initialize assistant
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(message):
    print("Assistant:", message)
    engine.say(message)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5)

        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.WaitTimeoutError:
        speak("I did not hear anything.")
    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
    except OSError:
        speak("Please check your microphone.")

    return ""

def run_assistant():
    speak("Hello! Your Python voice assistant is ready.")

    while True:
        command = listen()

        if "hello" in command:
            speak("Hello! How can I help you?")

        elif "time" in command:
            current_time = datetime.now().strftime("%I:%M %p")
            speak("The time is " + current_time)

        elif "date" in command:
            today = datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + today)

        elif "your name" in command:
            speak("I am your Python voice assistant.")

        elif "how are you" in command:
            speak("I am working perfectly.")

        elif "help" in command:
            speak("You can ask me for the time, date, or my name.")

        elif "exit" in command or "stop" in command:
            speak("Goodbye! Have a nice day.")
            break

        elif command:
            speak("I do not know that command yet.")

if __name__ == "__main__":
    run_assistant()

