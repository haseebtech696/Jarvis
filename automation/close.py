import pyautogui as ui
from Head.Mouth import speak
from Data.dlg_data.dlg import *
import random

closed_random = random.choice(close_dlg)

def close():
    speak(closed_random)
    ui.hotkey('alt', 'f4')

