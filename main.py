import json
import random
import time
import pywhatkit as kit
import schedule
from datetime import datetime

# Charger les contacts
with open("contacts.json", "r", encoding="utf-8") as f:
    contacts = json.load(f)

# Charger les messages
with open("messages.json", "r", encoding="utf-8") as f:
    messages = json.load(f)

# Générer un message personnalisé
def generate_message(period, contact_name):
    template = random.choice(messages[period])
    return template.replace("{name}", contact_name)

# Envoyer un message WhatsApp
def send_whatsapp_message(phone_number, message):
    print(f"Envoi à {phone_number} -> {message}")
    kit.sendwhatmsg_instantly(
        phone_no=phone_number,
        message=message,
        wait_time=20,
        tab_close=True,
        close_time=3
    )
    time.sleep(10)  # Pause entre les envois

# Envoyer les messages du matin
def send_morning_messages():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Messages du matin")
    for contact in contacts:
        msg = generate_message("morning", contact["name"])
        send_whatsapp_message(contact["phone"], msg)

# Envoyer les messages du soir
def send_evening_messages():
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Messages du soir")
    for contact in contacts:
        msg = generate_message("evening", contact["name"])
        send_whatsapp_message(contact["phone"], msg)

# Planification des tâches
schedule.every().day.at("07:00").do(send_morning_messages)
schedule.every().day.at("20:00").do(send_evening_messages)

print("✅ Automatisation lancée ! En attente de 07:00 et 20:00...")

# Boucle principale
while True:
    schedule.run_pending()
    time.sleep(30)

    