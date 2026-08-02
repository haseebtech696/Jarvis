import random
import threading
import time

advice_pending = False

INTERVALS = [
    30,
    45,
    60,
    90,
    120,
    180,
    240,
    300
]


def advice_loop():

    global advice_pending

    while True:

        try:
            time.sleep(random.choice(INTERVALS))
            advice_pending = True

        except Exception as e:
            print(f"[ADVICE THREAD ERROR] {e}")


def start_advice_thread():

    thread = threading.Thread(
        target=advice_loop,
        daemon=True
    )

    thread.start()