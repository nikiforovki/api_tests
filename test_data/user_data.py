from faker import Faker
from uuid import uuid4

fake = Faker()


def generate_user_data():
    email = f"test{uuid4()}@test.ru"
    password = fake.password()
    name = fake.name()
    return {
        "email": email,
        "password": password,
        "name": name
    }
