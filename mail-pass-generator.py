# Good luck! ~ LEXORA Cybersecutity & Development ~

import random
import string
import pyperclip
import keyboard
from faker import Faker
from unidecode import unidecode
from plyer import notification
import time
import os

locales = ['de_DE', 'fr_FR', 'en_GB', 'en_US', 'pt_PT', 'es_ES', 'sv_SE', 'cs_CZ', 'en_CA', 'ro_RO', 'it_IT']

def generate_email():
    try:
        locale = random.choice(locales)
        fake = Faker(locale)
        name = unidecode(fake.first_name().lower())
        surname = unidecode(fake.last_name().lower())
        formats = [
            f"{surname}.{name}",
            f"{surname}_{name}",
            f"{name}.{surname}",
            f"{name}_{surname}",
            f"{surname}{name}",
            f"{name}{surname}"
        ]
        email = random.choice(formats)
        if random.random() < 0.35:
            year = random.randint(1980, 2004)
            email += str(year) if random.random() < 0.5 else str(year)[-2:]
        print(f"Почта: {email} ({locale})")
        pyperclip.copy(email)
        keyboard.press_and_release('ctrl+v')
    except Exception as e:
        print(f"Ошибка генерации почты: {e}")

def check_password(password):
    has_digit = any(char.isdigit() for char in password)
    has_letter = any(char.isalpha() for char in password)
    has_special = any(char in string.punctuation for char in password)
    return has_digit and has_letter and has_special

def generate_password():
    try:
        while True:
            length = random.randint(9, 18)
            characters = string.ascii_letters + string.digits + string.punctuation
            password = ''.join(random.choice(characters) for _ in range(length))
            if check_password(password):
                break
        print(f"Пароль: {password}")
        pyperclip.copy(password)
        keyboard.press_and_release('ctrl+v')
    except Exception as e:
        print(f"Ошибка генерации пароля: {e}")

def notify_and_exit():
    notification.notify(
        title='Generator',
        app_name='Generator',
        app_icon='icon.ico',
        message='Программа остановлена.',
        timeout=2
    )
    time.sleep(2)
    exit_script()

def exit_script():
    print("Script stopped.")
    os._exit(0)

notification.notify(
    title='Generator',
    app_name='Generator',
    app_icon='icon.ico',
    message='Нажмите F2 для генерации email, F4 для генерации пароля. Esc для остановки.',
    timeout=10
)

keyboard.add_hotkey('f2', generate_email)
keyboard.add_hotkey('f4', generate_password)
keyboard.add_hotkey('esc', notify_and_exit)

print("Запустились.")

try:
    keyboard.wait('esc')
except KeyboardInterrupt:
    notify_and_exit()

print("Goodbye!")

# Good luck! ~ LEXORA Cybersecutity & Development ~
