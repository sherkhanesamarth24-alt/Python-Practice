
import speech_recognition as sr
from datetime import datetime
from pathlib import Path


class SpeechRecognitionSystem:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.output_file = Path("recognized_speech.txt")

    def listen(self):

        try:
            with sr.Microphone() as source:

                print("\nAdjusting microphone...")
                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

                print("Speak now...")

                audio = self.recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=15
                )

                print("Processing speech...")

                text = self.recognizer.recognize_google(
                    audio,
                    language="en-IN"
                )

                return text

        except sr.UnknownValueError:
            print("Could not understand the audio.")

        except sr.RequestError:
            print("Speech recognition service unavailable.")

        except sr.WaitTimeoutError:
            print("No speech detected.")

        except OSError:
            print("Microphone error.")

        return None

    def save_text(self, text):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with self.output_file.open(
            "a",
            encoding="utf-8"
        ) as file:

            file.write(f"\n[{timestamp}]\n")
            file.write(text + "\n")

        print("Text saved successfully!")

    def run(self):

        print("===== AI SPEECH RECOGNITION =====")

        while True:

            print("\n1. Start Recording")
            print("2. Exit")

            choice = input("Enter choice: ")

            if choice == "1":

                result = self.listen()

                if result:
                    print("\nRecognized Text:", result)
                    self.save_text(result)

            elif choice == "2":
                print("Program closed.")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":

    system = SpeechRecognitionSystem()
    system.run()

