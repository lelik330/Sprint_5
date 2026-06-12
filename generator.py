import random

def generate_unique_email():
    random_digits = random.randint(100, 999)
    email = f"dima_dmitriev_47_{random_digits}@yandex.ru"
    return email
