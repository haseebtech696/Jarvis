import asyncio
import threading
import os
import edge_tts
import pygame

voice = "en-AU-WilliamNeural"
Buffer_Size = 1024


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
            print(f"Attempt {attempts}: {e}")


async def amain(TEXT, output_file) -> None:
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
        print(f"Error: {e}")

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
        print(f"Error: {e}")


def speak(TEXT, output_file=None):
    if output_file is None:
        output_file = f"{os.getcwd()}/speak.mp3"

    asyncio.run(amain(TEXT, output_file))


speak("Hello, I am Jarvis. How can I help you?")