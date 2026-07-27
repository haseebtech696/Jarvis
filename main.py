from colorama import Fore, Style, init

from Head.Mouth import *
from Head.Ear import *
from Head.brain import *
from Functions.wish import wish
from Functions.welcome import welcome

init(autoreset=True)


def get_command():
    typed = input(Fore.CYAN + "[CMD] Type here (or press ENTER to speak): ").strip()

    if typed:
        print(Fore.YELLOW + f"[CMD] Typed Command Received : {typed}")
        return typed.lower()

    spoken = listener().lower()

    print(Fore.YELLOW + f"[CMD] Spoken Command Received : {spoken}")

    return spoken


SLEEP_WORDS = ["sleep", "stop", "exit", "bye", "go to sleep", "quiet"]


def jarvis():

    print(Fore.CYAN + "[JARVIS] Starting up... Say 'habibi' anytime to wake me up")

    wish()

    while True:

        print(Fore.GREEN + "[JARVIS] Idle Listening For Wake Word...")

        text = listener().lower()

        if "habibi" in text:

            print(Fore.MAGENTA + "[JARVIS] Wake Word 'habibi' Detected! Entering Conversation Mode")

            welcome()

            while True:

                command = get_command()

                if not command:
                    continue

                if command in SLEEP_WORDS:
                    print(Fore.MAGENTA + f"[JARVIS] Sleep Word '{command}' Detected - Going Back To Idle Listening")
                    break

                brain(command)


print(Fore.CYAN + "[JARVIS] main.py Loaded")

jarvis()