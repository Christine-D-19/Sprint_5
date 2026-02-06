import random
import string


def generate_email(
        first_name="kristina",
        last_name="bogoslovskaya",
        cohort="44",
        domain="yandex.com"
):
    random_number = random.randint(100, 999)
    return f"{first_name}_{last_name}_{cohort}_{random_number}@{domain}"


def generate_password(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))
