import random
import string
import requests
import platform

def generate_random_code(length=3):
    letters = string.ascii_uppercase
    return ''.join(random.choice(letters) for _ in range(length))

def send_message_to_telegram(chat_id, token, message):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': message
    }
    requests.post(url, data=payload)

def main():
    user_name = platform.uname().nodename
    random_code = generate_random_code()

    chat_id = 8012856656
    token = '8468165702:AAHD08K4JugVPyCze00j1qbluTs6iyjf1mw'

    message = f"Nom d'utilisateur: {user_name}\nCode: {random_code}"
    send_message_to_telegram(chat_id, token, message)

if __name__ == "__main__":
    main()