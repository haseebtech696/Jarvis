from colorama import Fore, init

from Head.Mouth import *
from Head.Ear import *
from Head.brain import *
import random
import time

from Functions.wish import wish
from Functions.welcome import welcome

from automation.open import open
from automation.close import close
from Functions.check_online_offline import internet_status
from friday.fspeak import Fspeak
from friday.f2speak import speak

from Functions.random_advice import get_random_advice
from Functions import proactive_advice
from Functions.proactive_advice import start_advice_thread

from Data.dlg_data.dlg import *

init(autoreset=True)


# Command Input

def get_command():

    typed = input(
        Fore.CYAN +
        "[CMD] Type here (or press ENTER to speak): "
    ).strip()

    if typed:

        print(
            Fore.YELLOW +
            f"[CMD] Typed Command Received : {typed}"
        )

        return typed.lower()

    spoken = listener()

    if not spoken:
        return ""

    spoken = spoken.lower().strip()

    print(
        Fore.YELLOW +
        f"[CMD] Spoken Command Received : {spoken}"
    )

    return spoken


# Sleep Words

SLEEP_WORDS = [
    "sleep",
    "stop",
    "exit",
    "bye",
    "go to sleep",
    "quiet"
]



# Open Prefix

OPEN_PREFIX = (
    "open",
    "launch",
    "start",
    "show me",
    "visit",
    "go to",
    "kholo",
)


# Main Jarvis

def jarvis():

    print(
        Fore.CYAN +
        "[JARVIS] Starting..."
    )

    wish()

    start_advice_thread()

    while True:

        # Proactive Advice

        if proactive_advice.advice_pending:

            try:

                advice = get_random_advice()

                print(
                    Fore.BLUE +
                    f"[ADVICE] {advice}"
                )

                if internet_status():
                    speak(advice)
                else:
                    Fspeak(advice)

            except Exception as e:

                print(
                    Fore.RED +
                    f"[ADVICE ERROR] {e}"
                )

            proactive_advice.advice_pending = False


        print(
            Fore.GREEN +
            "[JARVIS] Waiting For Wake Word..."
        )

        wake = listener()

        if not wake:
            continue

        wake = wake.lower().strip()

        # Wake Word Variations

        WAKE_WORDS = [
            "habibi",
            "hubby",
            "hobby",
            "habiby",
            "hey bibi",
            "hey baby"
        ]

        if not any(word in wake for word in WAKE_WORDS):
            continue

        print(
            Fore.MAGENTA +
            "[JARVIS] Wake Word Detected."
        )

        welcome()

        while True:

            command = get_command()

            if not command:
                continue

            # Sleep

            if command in SLEEP_WORDS:

                print(
                    Fore.MAGENTA +
                    "[JARVIS] Going Back To Sleep..."
                )

                break

            # OPEN

            elif command.startswith(OPEN_PREFIX):

                for word in [
                    "open",
                    "launch",
                    "start",
                    "show me",
                    "visit",
                    "go to",
                    "kholo"
                ]:
                    command = command.replace(word, "")

                command = command.strip()

                open(command)

            # OPEN DATASET

            elif command in open_input:

                for word in [
                    "big",
                    "kholo",
                    "khologe",
                ]:
                    command = command.replace(word, "")

                command = command.strip()

                open(command)

            # CLOSE

            elif command in close_input:

                for word in [
                    "close",
                    "band",
                    "application",
                    "app",
                ]:
                    command = command.replace(word, "")

                command = command.strip()

                close(command)

            # AI Brain

            else:

                brain(command)


print(
    Fore.CYAN +
    "[JARVIS] main.py Loaded Successfully."
)


def check_jarvis():

    if internet_status():

        print(Fore.GREEN + "[SYSTEM] Online Mode")

        x = random.choice(online_dlg)

        speak(x)

    else:

        print(Fore.YELLOW + "[SYSTEM] Offline Mode")

        x = random.choice(offline_dlg)

        Fspeak(x)

    jarvis()


if __name__ == "__main__":
    check_jarvis()