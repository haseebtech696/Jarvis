from datetime import date
import datetime

from Data.dlg_data.dlg import good_morningdlg
from Head.Mouth import speak
import random
from Data.dlg_data.dlg import *
from colorama import Fore, init

init(autoreset=True)

today = date.today()
formatted_date = today.strftime("%d/%m/%Y")
nowx = datetime.datetime.now()

def wish():
    current_hour = nowx.hour

    print(Fore.CYAN + f"[WISH] Time is {nowx.strftime('%H:%M')} on {formatted_date}")

    if 5 <= current_hour < 12:
        gd_dlg = random.choice(good_morningdlg)
        speak(gd_dlg)

    elif 12 <= current_hour < 17:
        gd_dlg = random.choice(good_afternoondlg)
        speak(gd_dlg)

    elif 17 <= current_hour < 21:
        gd_dlg = random.choice(good_eveningdlg)
        speak(gd_dlg)

    else:
        gd_dlg =random.choice(good_nightdlg)
        speak(gd_dlg)