import time
import random
import webbrowser
import difflib
import requests
import pyautogui as ui
import socket
import re
from urllib.parse import quote_plus

from Head.Mouth import speak
from Data.dlg_data.dlg import open_dld


# Configuration


REQUEST_TIMEOUT = 1.5
FUZZY_MATCH_CUTOFF = 0.60
SEARCH_DELAY = 0.5


websites = {

    # ================= Search Engines =================
    "google": "https://www.google.com",
    "bing": "https://www.bing.com",
    "yahoo": "https://www.yahoo.com",
    "duckduckgo": "https://duckduckgo.com",
    "brave": "https://search.brave.com",

    # ================= AI =================
    "chatgpt": "https://chat.openai.com",
    "openai": "https://openai.com",
    "gemini": "https://gemini.google.com",
    "claude": "https://claude.ai",
    "perplexity": "https://www.perplexity.ai",
    "copilot": "https://copilot.microsoft.com",
    "grok": "https://grok.com",
    "deepseek": "https://chat.deepseek.com",

    # ================= Social =================
    "facebook": "https://facebook.com",
    "instagram": "https://instagram.com",
    "twitter": "https://twitter.com",
    "x": "https://x.com",
    "linkedin": "https://linkedin.com",
    "reddit": "https://reddit.com",
    "discord": "https://discord.com",
    "telegram": "https://web.telegram.org",
    "whatsapp": "https://web.whatsapp.com",
    "threads": "https://threads.net",
    "snapchat": "https://snapchat.com",
    "pinterest": "https://pinterest.com",
    "tumblr": "https://tumblr.com",

    # ================= Videos =================
    "youtube": "https://youtube.com",
    "netflix": "https://netflix.com",
    "prime video": "https://primevideo.com",
    "amazon prime": "https://primevideo.com",
    "disney": "https://disneyplus.com",
    "disney plus": "https://disneyplus.com",
    "hulu": "https://hulu.com",
    "twitch": "https://twitch.tv",
    "vimeo": "https://vimeo.com",

    # ================= Music =================
    "spotify": "https://spotify.com",
    "soundcloud": "https://soundcloud.com",
    "apple music": "https://music.apple.com",
    "youtube music": "https://music.youtube.com",
    "jiosaavn": "https://www.jiosaavn.com",
    "gaana": "https://gaana.com",

    # ================= Shopping =================
    "amazon": "https://amazon.com",
    "ebay": "https://ebay.com",
    "walmart": "https://walmart.com",
    "etsy": "https://etsy.com",
    "daraz": "https://daraz.pk",
    "alibaba": "https://alibaba.com",
    "aliexpress": "https://aliexpress.com",

    # ================= Programming =================
    "github": "https://github.com",
    "gitlab": "https://gitlab.com",
    "stackoverflow": "https://stackoverflow.com",
    "stack overflow": "https://stackoverflow.com",
    "python": "https://python.org",
    "pypi": "https://pypi.org",
    "kaggle": "https://kaggle.com",
    "huggingface": "https://huggingface.co",
    "hugging face": "https://huggingface.co",
    "leetcode": "https://leetcode.com",
    "hackerrank": "https://hackerrank.com",
    "codeforces": "https://codeforces.com",
    "replit": "https://replit.com",
    "colab": "https://colab.research.google.com",

    # ================= Learning =================
    "coursera": "https://coursera.org",
    "udemy": "https://udemy.com",
    "edx": "https://edx.org",
    "w3schools": "https://w3schools.com",
    "geeksforgeeks": "https://geeksforgeeks.org",
    "freecodecamp": "https://freecodecamp.org",
    "codecademy": "https://codecademy.com",
    "khan academy": "https://khanacademy.org",

    # ================= Google =================
    "gmail": "https://mail.google.com",
    "google drive": "https://drive.google.com",
    "drive": "https://drive.google.com",
    "google docs": "https://docs.google.com",
    "google sheets": "https://sheets.google.com",
    "google maps": "https://maps.google.com",
    "maps": "https://maps.google.com",
    "google translate": "https://translate.google.com",
    "translate": "https://translate.google.com",
    "google photos": "https://photos.google.com",
    "google calendar": "https://calendar.google.com",
    "google meet": "https://meet.google.com",

    # ================= Microsoft =================
    "microsoft": "https://microsoft.com",
    "office": "https://office.com",
    "outlook": "https://outlook.live.com",
    "onedrive": "https://onedrive.live.com",
    "teams": "https://teams.microsoft.com",

    # ================= Productivity =================
    "notion": "https://notion.so",
    "trello": "https://trello.com",
    "slack": "https://slack.com",
    "zoom": "https://zoom.us",
    "canva": "https://canva.com",
    "figma": "https://figma.com",
    "miro": "https://miro.com",

    # ================= Freelancing =================
    "fiverr": "https://fiverr.com",
    "upwork": "https://upwork.com",
    "freelancer": "https://freelancer.com",
    "peopleperhour": "https://peopleperhour.com",
    "toptal": "https://toptal.com",

    # ================= Cloud =================
    "aws": "https://aws.amazon.com",
    "azure": "https://azure.microsoft.com",
    "google cloud": "https://cloud.google.com",
    "firebase": "https://firebase.google.com",
    "vercel": "https://vercel.com",
    "netlify": "https://netlify.com",

    # ================= News =================
    "bbc": "https://bbc.com",
    "cnn": "https://cnn.com",
    "reuters": "https://reuters.com",
    "aljazeera": "https://aljazeera.com",
    "the guardian": "https://theguardian.com",

    # ================= Finance =================
    "paypal": "https://paypal.com",
    "stripe": "https://stripe.com",
    "wise": "https://wise.com",
    "binance": "https://binance.com",
    "coinbase": "https://coinbase.com",
    "tradingview": "https://tradingview.com",

    # ================= Travel =================
    "booking": "https://booking.com",
    "airbnb": "https://airbnb.com",
    "uber": "https://uber.com",
    "careem": "https://careem.com",

    # ================= Entertainment =================
    "imdb": "https://imdb.com",
    "rotten tomatoes": "https://rottentomatoes.com",

    # ================= Sports =================
    "espn": "https://espn.com",
    "cricbuzz": "https://cricbuzz.com",
    "espn cricinfo": "https://espncricinfo.com",

    # ================= Email =================
    "proton mail": "https://mail.proton.me",
    "yahoo mail": "https://mail.yahoo.com",

    # ================= Utilities =================
    "weather": "https://weather.com",
    "speedtest": "https://speedtest.net",
    "time": "https://time.is",

    # ================= Pakistan =================
    "nadra": "https://www.nadra.gov.pk",
    "hec": "https://www.hec.gov.pk",
    "nust": "https://nust.edu.pk",
    "uet": "https://uet.edu.pk",
    "pu": "https://pu.edu.pk",
    "lums": "https://lums.edu.pk",

    # ================= Brands =================
    "apple": "https://apple.com",
    "samsung": "https://samsung.com",
    "xiaomi": "https://mi.com",
    "oneplus": "https://oneplus.com",
    "hp": "https://hp.com",
    "dell": "https://dell.com",
    "lenovo": "https://lenovo.com",
    "acer": "https://acer.com",
    "asus": "https://asus.com",
}


COMMON_DOMAINS = [
    ".com",
    ".org",
    ".net",
    ".io",
    ".ai",
    ".co",
    ".app",
    ".dev",
    ".edu",
    ".gov",
    ".pk",
]

# cache websites that have already been found
website_cache = {}

# Console Logger

def log_info(message):
    print(f"[INFO] {message}")

def log_success(message):
    print(f"[SUCCESS] {message}")

def log_warning(message):
    print(f"[WARNING] {message}")

def log_error(message):
    print(f"[ERROR] {message}")



# Random Dialogues

def random_open_dialogue():

    dialogues = list(open_dld)

    extra = [
        "Certainly sir.",
        "Right away sir.",
        "One moment please.",
        "Working on it sir.",
        "Opening it for you.",
        "Please wait a second.",
        "Immediately sir.",
        "As you wish sir.",
        "Sure sir.",
        "Understood sir.",
        "Processing your request.",
        "Allow me a moment.",
        "On it sir.",
        "Executing your command.",
        "Opening now sir."
    ]

    dialogues.extend(extra)

    return random.choice(dialogues)


def random_success_dialogue():

    success = [
        "Successfully executed sir.",
        "The requested task has been completed.",
        "Outcome should now be visible on your screen sir.",
        "Everything is ready.",
        "Done sir.",
        "Task completed successfully.",
        "Operation completed.",
        "Mission accomplished sir.",
        "Please check your screen.",
        "The command has been executed successfully.",
        "I have completed your request.",
        "Your request has been fulfilled.",
        "Finished successfully.",
        "Execution completed without errors."
    ]

    return random.choice(success)


# Website Aliases

aliases = {

    "yt": "youtube",
    "ytube": "youtube",
    "youtube app": "youtube",

    "gpt": "chatgpt",
    "chat gpt": "chatgpt",

    "gh": "github",
    "git": "github",

    "fb": "facebook",

    "insta": "instagram",
    "ig": "instagram",

    "mail": "gmail",

    "maps": "google maps",

    "drive": "google drive",

    "docs": "google docs",

    "sheets": "google sheets",

    "slides": "google slides",

    "meet": "google meet",

    "translate": "google translate",

    "photos": "google photos",

    "music": "youtube music",

    "prime": "prime video",

    "amazon prime": "prime video",

    "x": "twitter",

    "ms": "microsoft",

    "vs code": "visual studio code",

    "vscode": "visual studio code"
}

# Internet Connection

def internet_available():
    """
    Returns True if an internet connection is available.
    """

    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True

    except OSError:
        return False



# Normalize Text

def normalize_text(text):

    text = text.lower().strip()

    # remove multiple spaces
    text = " ".join(text.split())

    return text



# Remove Unwanted Words


def clean_command(text):

    words = [
        "open",
        "launch",
        "start",
        "visit",
        "go to",
        "website",
        "site",
        "web",
        "application",
        "app"
    ]

    text = normalize_text(text)

    for word in words:
        text = text.replace(word, "")

    return normalize_text(text)


# Apply Website Alias


def apply_alias(name):

    if name in aliases:
        return aliases[name]

    return name


# Detect Direct URL


def is_direct_url(text):

    pattern = re.compile(

        r'^(https?:\/\/)?'
        r'([a-zA-Z0-9-]+\.)+'
        r'[a-zA-Z]{2,}$'

    )

    return bool(pattern.match(text))


# Convert to URL


def convert_to_url(text):

    if text.startswith("http://") or text.startswith("https://"):
        return text

    return "https://" + text


# Check Website Exists


def is_valid_url(url):

    try:

        response = requests.head(
            url,
            allow_redirects=True,
            timeout=REQUEST_TIMEOUT
        )

        return response.status_code < 400

    except requests.RequestException:

        return False


# Find Closest Website

def closest_website(name):

    matches = difflib.get_close_matches(
        name,
        websites.keys(),
        n=1,
        cutoff=FUZZY_MATCH_CUTOFF
    )

    if matches:
        return matches[0]

    return None



# Search Google

def google_search(query):

    query = quote_plus(query)

    url = f"https://www.google.com/search?q={query}"

    log_info("Searching Google...")

    webbrowser.open(url)

    speak(random_success_dialogue())


# Try Common Domains

def try_common_domains(name):

    # already cached

    if name in website_cache:

        return website_cache[name]

    for domain in COMMON_DOMAINS:

        url = f"https://www.{name}{domain}"

        log_info(f"Trying {url}")

        if is_valid_url(url):

            website_cache[name] = url

            return url

    return None


# Open URL Safely

def open_url(url):

    try:

        webbrowser.open(url)

        log_success("Website opened successfully.")

        speak(random_success_dialogue())

        return True

    except Exception as e:

        log_error(e)

        speak("Sorry sir. I could not open the requested website.")

        return False


# Safe Speak

def safe_speak(text):

    try:
        speak(text)

    except Exception as e:

        print(e)


# Safe Sleep

def wait(seconds=SEARCH_DELAY):

    try:
        time.sleep(seconds)

    except Exception:
        pass



# Print Divider


def divider():

    print("=" * 60)



# Open Application

def appopen(text):

    try:

        divider()

        log_info("Application Launch Request Received.")

        app_name = clean_command(text)

        if not app_name:

            log_warning("No application name detected.")

            safe_speak("Sorry sir. Please tell me which application you want me to open.")

            return

        safe_speak(f"{random_open_dialogue()} Opening {app_name}.")

        log_info(f"Searching for '{app_name}'")

        ui.press("win")

        wait()

        ui.write(app_name, interval=0.02)

        wait(0.6)

        ui.press("enter")

        wait(1)

        log_success(f"{app_name} launched successfully.")

        safe_speak(random_success_dialogue())

    except ui.FailSafeException:

        log_error("PyAutoGUI FailSafe Triggered.")

        safe_speak(
            "Emergency stop activated. Please move the mouse away from the corner and try again."
        )

    except KeyboardInterrupt:

        log_warning("Operation cancelled by user.")

        safe_speak("Operation cancelled sir.")

    except Exception as e:

        log_error(e)

        safe_speak(
            "Sorry sir. I couldn't open the requested application."
        )

    finally:

        divider()

# Open Website


def openweb(text):

    try:

        divider()

        log_info("Website Open Request Received.")

        website = clean_command(text)

        if not website:

            log_warning("No website name provided.")

            safe_speak(
                "Sorry sir. Please tell me which website you want me to open."
            )

            return

        website = apply_alias(website)

        safe_speak(f"{random_open_dialogue()} Opening {website}.")

        log_info(f"Requested Website : {website}")

        # Direct URL

        if is_direct_url(website):

            url = convert_to_url(website)

            log_info("Direct URL detected.")

            open_url(url)

            return

        # Cached Website


        if website in website_cache:

            log_success("Website found in cache.")

            open_url(website_cache[website])

            return

        # Exact Match


        if website in websites:

            log_success("Website found in database.")

            website_cache[website] = websites[website]

            open_url(websites[website])

            return


        # Fuzzy Match

        closest = closest_website(website)

        if closest:

            log_warning(
                f"No exact match found. Using '{closest}' instead."
            )

            website_cache[website] = websites[closest]

            safe_speak(
                f"I found the closest website. Opening {closest}."
            )

            open_url(websites[closest])

            return

        # Internet Required


        if not internet_available():

            log_error("No Internet Connection.")

            safe_speak(
                "Sorry sir. Internet connection is unavailable."
            )

            return

        # Try Common Domains


        log_info("Trying common domains...")

        domain_url = try_common_domains(website)

        if domain_url:

            log_success("Website found using common domains.")

            open_url(domain_url)

            return

        # Google Search

        log_warning("Website not found.")

        safe_speak(
            "I couldn't find an exact website. Searching Google instead."
        )

        google_search(website)

    except KeyboardInterrupt:

        log_warning("Operation Cancelled.")

        safe_speak("Operation cancelled sir.")

    except requests.RequestException as e:

        log_error(e)

        safe_speak(
            "A network error occurred while opening the website."
        )

    except Exception as e:

        log_error(e)

        safe_speak(
            "Sorry sir. Something went wrong while opening the website."
        )

    finally:

        divider()

# Open Command Router

def open(text):

    try:

        divider()

        command = normalize_text(text)

        log_info(f"Received Command : {command}")

        if not command:

            safe_speak("Sorry sir. I didn't receive any command.")
            return

        # Remove trigger words

        cleaned = clean_command(command)

        if not cleaned:

            safe_speak("Please tell me what you would like me to open.")
            return

        # Explicit Website

        if any(word in command for word in [
            "website",
            "site",
            "webpage",
            "web"
        ]):

            log_info("Website command detected.")

            openweb(cleaned)

            return

        # Explicit Application

        if any(word in command for word in [
            "app",
            "application",
            "software",
            "program"
        ]):

            log_info("Application command detected.")

            appopen(cleaned)

            return

        # Direct URL

        if is_direct_url(cleaned):

            log_info("Direct URL detected.")

            openweb(cleaned)

            return

        # Website Database

        if cleaned in websites:

            log_info("Website found in database.")

            openweb(cleaned)

            return

        # Website Alias

        if cleaned in aliases:

            log_info("Website alias detected.")

            openweb(cleaned)

            return

        # Close Website Match

        if closest_website(cleaned):

            log_info("Closest website match detected.")

            openweb(cleaned)

            return

        # Default

        log_info("Assuming application request.")

        appopen(cleaned)

    except KeyboardInterrupt:

        log_warning("Operation cancelled.")

        safe_speak("Operation cancelled sir.")

    except Exception as e:

        log_error(e)

        safe_speak(
            "Sorry sir. I couldn't process your command."
        )

    finally:

        divider()


# Testing

if __name__ == "__main__":

    divider()

    print("Jarvis Open Module Ready")

    divider()

    while True:

        try:

            command = input("\nCommand : ").strip()

            if not command:
                continue

            if command.lower() in [
                "exit",
                "quit",
                "close",
                "stop"
            ]:

                print("Goodbye.")
                break

            open(command)

        except KeyboardInterrupt:

            print("\nProgram terminated.")

            break

        except Exception as e:

            log_error(e)