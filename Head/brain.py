import sys
import threading
import time
import traceback
import webbrowser
import wikipedia

from Head.Mouth import speak
from training_model.model import mind


# ======================================================
# Q&A File
# ======================================================

qa_file_path = (
    r"C:\Users\Smart Resource\OneDrive\Desktop\Jarvis"
    r"\Jarvis\Data\Brain_Data\qna_data.txt"
)


# ======================================================
# Load Existing Q&A
# ======================================================

def load_qa_data(file_path):

    qa_dict = {}

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                if "=" not in line:
                    continue

                question, answer = line.split("=", 1)

                qa_dict[question.strip().lower()] = answer.strip()

    except FileNotFoundError:
        pass

    return qa_dict


qa_dict = load_qa_data(qa_file_path)


# ======================================================
# Save Q&A
# ======================================================

def save_qa_data(file_path, qa_dict):

    with open(file_path, "w", encoding="utf-8") as file:

        for question, answer in qa_dict.items():
            file.write(f"{question} = {answer}\n")


# ======================================================
# Animated Printing
# ======================================================

def print_animated_message(message):

    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.02)

    print()


# ======================================================
# Google Search
# ======================================================

def google_search(query):

    query = (
        query.replace("jarvis", "")
             .replace("who is", "")
             .replace("what is", "")
             .replace("search", "")
             .strip()
    )

    if not query:
        speak("I didn't understand.")
        print("I didn't understand.")
        return

    url = "https://www.google.com/search?q=" + query

    webbrowser.open_new_tab(url)

    message = f"I couldn't find that in my brain. I opened Google for {query}."

    print(message)
    speak(message)


# ======================================================
# Wikipedia Search
# ======================================================

def wiki_search(prompt):

    search_prompt = (
        prompt.replace("jarvis", "")
              .replace("wikipedia", "")
              .strip()
    )

    try:

        summary = wikipedia.summary(search_prompt, sentences=3)

        print_thread = threading.Thread(
            target=print_animated_message,
            args=(summary,)
        )

        speak_thread = threading.Thread(
            target=speak,
            args=(summary,)
        )

        print_thread.start()
        speak_thread.start()

        print_thread.join()
        speak_thread.join()

        qa_dict[search_prompt.lower()] = summary

        save_qa_data(qa_file_path, qa_dict)

    except wikipedia.exceptions.DisambiguationError:

        message = "There are multiple results. Please be more specific."

        print(message)
        speak(message)

    except wikipedia.exceptions.PageError:

        google_search(search_prompt)

    except Exception as e:

        print("Wikipedia Error:", e)

        google_search(search_prompt)


# ======================================================
# Main Brain
# ======================================================

def brain(text):

    try:

        response = mind(text)

        if response is None:

            wiki_search(text)

            return

        print_thread = threading.Thread(
            target=print_animated_message,
            args=(response,)
        )

        speak_thread = threading.Thread(
            target=speak,
            args=(response,)
        )

        print_thread.start()
        speak_thread.start()

        print_thread.join()
        speak_thread.join()

    except Exception as e:

        print("Brain Error:", e)
        traceback.print_exc()   # shows the full stack trace instead of hiding real bugs

        wiki_search(text)


# ======================================================
# Testing
# ======================================================

if __name__ == "__main__":

    while True:

        query = input("You : ")

        if query.lower() in ["exit", "quit", "bye"]:

            speak("Goodbye.")

            print("Jarvis : Goodbye.")

            break

        brain(query)