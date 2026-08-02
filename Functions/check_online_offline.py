import requests

def is_online(url="https://www.google.com", timeout=5):
    try:
        response = requests.get(url, timeout=timeout)
        return 200 <= response.status_code < 300
    except requests.RequestException:
        return False


def internet_status():
    status = is_online()

    if status:
        print("System is Online")
    else:
        print("System is Offline")

    return status