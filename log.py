import subprocess
import time
import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO

def get_user_input(prompt):
    return input(prompt)

def display_contacts(contacts):
    for i, contact in enumerate(contacts, 1):
        print(f"{i}) {contact['name']} ({contact['number']})")

def capture_screen():
    # Commande adb pour capturer l'écran
    result = subprocess.run(['adb', 'exec-out', 'screencap', '-p'], capture_output=True, text=True)
    return result.stdout

def update_screen_label(label, image):
    photo = ImageTk.PhotoImage(image)
    label.config(image=photo)
    label.image = photo

def main():
    valid_codes = ['ABC', 'DEF', 'GHI']  # Remplacez par les codes que vous avez reçus
    code = get_user_input("Entrez le code à 3 lettres: ").upper()

    if code not in valid_codes:
        print("Erreur, code invalide")
        return

    print("1) Contacts")
    print("2) Écran en temps réel")

    choice = get_user_input("Choisissez une option: ")

    if choice == '1':
        contacts = [
            {'name': 'Contact 1', 'number': '123-456-7890'},
            {'name': 'Contact 2', 'number': '098-765-4321'},
            # Ajoutez plus de contacts ici
        ]
        display_contacts(contacts)
        while True:
            action = get_user_input("Tapez 'exit' pour revenir en arrière: ")
            if action.lower() == 'exit':
                break

    elif choice == '2':
        print("Affichage de l'écran en temps réel...")
        root = tk.Tk()
        root.title("Écran en Temps Réel")
        label = tk.Label(root)
        label.pack()

        try:
            while True:
                screen_data = capture_screen()
                image = Image.open(BytesIO(screen_data))
                update_screen_label(label, image)
                root.update_idletasks()
                root.update()
                time.sleep(0.1)  # Intervalle de mise à jour (0.1 seconde)
        except KeyboardInterrupt:
            print("Arrêt de l'affichage de l'écran en temps réel.")
        finally:
            root.destroy()

if __name__ == "__main__":
    main()