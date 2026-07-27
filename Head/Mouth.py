import asyncio
import threading
import os
import edge_tts
import pygame
from colorama import Fore, init
import sys
import time

init(autoreset=True)

voice = "en-AU-WilliamNeural"
Buffer_Size = 1024


def print_animated_message(message):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.18)
    print()


def remove_file(file_path):
    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        try:
            with open(file_path, "wb"):
                pass

            os.remove(file_path)
            break

        except Exception as e:
            attempts += 1
            print(Fore.RED + f"[MOUTH] Attempt {attempts}: {e}")


async def amain(TEXT, output_file):
    try:
        cm_txt = edge_tts.Communicate(TEXT, voice)
        await cm_txt.save(output_file)

        thread = threading.Thread(
            target=play_audio,
            args=(output_file,)
        )

        thread.start()
        thread.join()

    except Exception as e:
        print(Fore.RED + f"[MOUTH] Error: {e}")

    finally:
        remove_file(output_file)


def play_audio(file_path):
    try:
        pygame.init()
        pygame.mixer.init()

        sound = pygame.mixer.Sound(file_path)
        sound.play()

        while pygame.mixer.get_busy():
            pygame.time.wait(10)

        pygame.quit()

    except Exception as e:
        print(Fore.RED + f"[MOUTH] Error: {e}")


def speak1(TEXT, output_file=None):
    if output_file is None:
        output_file = os.path.join(os.getcwd(), "speak.mp3")

    print(Fore.BLUE + f"[MOUTH] Speaking : {TEXT}")

    asyncio.run(amain(TEXT, output_file))


def speak(text):
    t1 = threading.Thread(target=speak1, args=(text,))
    t2 = threading.Thread(target=print_animated_message, args=(text,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()


