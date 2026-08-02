import requests


def get_random_advice():
    try:
        response = requests.get(
            "https://api.adviceslip.com/advice",
            timeout=5
        )
        response.raise_for_status()

        data = response.json()

        return data["slip"]["advice"]

    except (requests.RequestException, ValueError, KeyError) as e:
        print(f"[ADVICE] Could not fetch advice: {e}")
        return "Stay positive and keep moving forward."