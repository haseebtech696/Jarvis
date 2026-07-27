import speech_recognition as sr
import os
import threading
from deep_translator import GoogleTranslator
from colorama import Fore, Style, init

init(autoreset=True)


def trans_hindi_to_eng(text):
    translated = GoogleTranslator(
        source="auto",
        target="en"
    ).translate(text)

    return translated


def listener():

    recognizer = sr.Recognizer()

    recognizer.dynamic_energy_threshold = True
    recognizer.dynamic_energy_ratio =1
    recognizer.dynamic_energy_adjustment_damping = 0.04
    recognizer.energy_threshold = 35000
    recognizer.pause_threshold = 0.2
    recognizer.non_speaking_duration = 0.1

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(
            source,
            duration=2
        )

        while True:

            try:

                print(Fore.GREEN + "[EAR] Listening...")

                audio = recognizer.listen(
                    source,
                    timeout=None
                )

                recognized_text = recognizer.recognize_google(
                    audio,
                    language="ur-PK"
                )

                translated = trans_hindi_to_eng(
                    recognized_text
                )

                print(Fore.YELLOW + f"[EAR] Heard : {translated}")

                return translated

            except sr.UnknownValueError:

                print(Fore.RED + "[EAR] Could Not Understand Audio")

            except sr.RequestError as e:

                print(Fore.RED + f"[EAR] Google API Error : {e}")

            except Exception as e:

                print(Fore.RED + f"[EAR] Unexpected Error : {e}")


while True:
    listener()