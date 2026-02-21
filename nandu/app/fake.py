from faker import Faker
from .models import Students
import random

fake = Faker()
def fake_db() ->None:
    try:
        for i in range(0,10):
            name=fake.name()
            age=random.randint(20,25)
            address=fake.address()
            email=fake.email()

            Students.objects.create(
                name=name,
                age=age,
                email=email,
                address=address,
            )

    except Exception as e:
        print(e)
        