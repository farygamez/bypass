import subprocess
import requests
import time
import os

# Remplacez ces variables par vos propres informations
TELEGRAM_BOT_TOKEN = '8322231794:AAGk_vSiPJgJCfug_yYTFhIydiNdVJG-pmA'
CHAT_ID = '7900231085'

# Fonction pour envoyer une image à votre bot Telegram
def send_image_to_telegram(image_path):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto'
    files = {'photo': open(image_path, 'rb')}
    data = {'chat_id': CHAT_ID}
    response = requests.post(url, files=files, data=data)
    return response.json()

# Fonction pour capturer l'écran avec adb
def capture_screen(output_path):
    subprocess.run(['adb', 'exec-out', 'screencap', '-p', '>', output_path])

# Chemin où enregistrer les captures d'écran
output_path = 'screenshot.png'

# Fonction pour envoyer un message "appareil éteint" à Telegram
def send_power_off_message():
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    payload = {
        'chat_id': CHAT_ID,
        'text': 'appareil éteint'
    }
    response = requests.post(url, data=payload)
    return response.json()

# Vérifier si le script s'exécute sur un appareil Android
try:
    subprocess.run(['adb', 'shell', 'getprop', 'ro.product.model'], check=True)
except subprocess.CalledProcessError:
    print("only android")
    exit(0)

# Fonction pour gérer le redémarrage du script
def restart_script():
    os.execv(sys.executable, ['python'] + sys.argv)

# Gérer le signal de termination pour redémarrage du script
# Note: Android n'a pas de signal de redémarrage comme les systèmes Linux traditionnels
# Nous devons utiliser un service Android pour redémarrer le script au démarrage

# Boucle infinie pour capturer et envoyer l'écran en temps réel
while True:
    try:
        capture_screen(output_path)
        send_image_to_telegram(output_path)
        time.sleep(0.016)  # Environ 60 images par seconde
    except Exception as e:
        send_power_off_message()
        time.sleep(1)  # Attendre 1 seconde avant de réessayer
