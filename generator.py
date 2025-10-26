import random
import string

def random_email():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=6)) + "@yandex.ru"

def random_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

def random_name():
    return ''.join(random.choices(string.ascii_letters, k=6))
