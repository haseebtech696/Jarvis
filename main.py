from colorama import Fore, init

from Head.Mouth import *
from Head.Ear import *
from Head.brain import *

from Functions.wish import wish
from Functions.welcome import welcome

from automation.open import open
from automation.close import close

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

    while True:

        print(
            Fore.GREEN +
            "[JARVIS] Waiting For Wake Word..."
        )

        wake = listener()

        if not wake:
            continue

        wake = wake.lower().strip()

        if "habibi" not in wake:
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

jarvis()