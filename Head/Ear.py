import speech_recognition as sr
import os
import threading
from deep_translator import GoogleTranslator
from colorama import Fore, Style, init

init(autoreset=True)

print("=" * 60)
print("[1] All Modules Imported Successfully")
print("=" * 60)


def print_loop():
    print("[2] print_loop() Started")
    while True:
        print(
            Fore.LIGHTGREEN_EX + "I am Listening...",
            end="\r",
            flush=True
        )


def trans_hindi_to_eng(text):
    print("\n[18] Translation Function Called")
    print(f"[19] Input Text : {text}")

    translated = GoogleTranslator(
        source="auto",
        target="en"
    ).translate(text)

    print(f"[20] Translation Complete : {translated}")

    return translated


def listener():

    print("\n" + "=" * 60)
    print("[3] listener() Started")
    print("=" * 60)

    recognizer = sr.Recognizer()

    print("[4] Recognizer Object Created")

    recognizer.dynamic_energy_threshold = True
    recognizer.energy_threshold = 1000
    recognizer.pause_threshold = 0.8
    recognizer.non_speaking_duration = 0.3

    print("[5] Recognizer Configured")

    print("[6] Opening Microphone...")

    with sr.Microphone() as source:

        print("[7] Microphone Opened Successfully")

        print("[8] Adjusting For Ambient Noise (2 Seconds)...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=2
        )

        print("[9] Calibration Finished")
        print("=" * 60)

        while True:

            try:

                print(
                    Fore.GREEN +
                    "\n[10] Waiting For Your Voice..."
                )

                audio = recognizer.listen(
                    source,
                    timeout=None
                )

                print("[11] Audio Captured Successfully")

                print("[12] Sending Audio To Google Speech API...")

                recognized_text = recognizer.recognize_google(
                    audio,
                    language="ur-PK"
                )

                print("[13] Speech Recognition Successful")

                print(
                    Fore.YELLOW +
                    f"[14] Recognized Text : {recognized_text}"
                )

                translated = trans_hindi_to_eng(
                    recognized_text
                )

                print(
                    Fore.CYAN +
                    f"[21] Final English Text : {translated}"
                )

                print("=" * 60)

                return translated

            except sr.UnknownValueError:

                print(
                    Fore.RED +
                    "[ERROR] Could Not Understand Audio"
                )

            except sr.RequestError as e:

                print(
                    Fore.RED +
                    f"[ERROR] Google API Error : {e}"
                )

            except Exception as e:

                print(
                    Fore.RED +
                    f"[ERROR] Unexpected Error : {e}"
                )


print("[22] Calling listener()")

result = listener()

print("\n[23] listener() Returned")

print(f"[24] Returned Value : {result}")

print("[25] Program Finished Successfully")