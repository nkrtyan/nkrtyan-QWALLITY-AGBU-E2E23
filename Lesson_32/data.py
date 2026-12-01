from faker import Faker
fake = Faker()

headers = {
    'Content-Type': 'application/json',
}

register_body = {
                "first_name": fake.first_name(),
                "email": fake.email(),
                "username": fake.user_name(),
                "password": fake.password(),
                "role_id": 2,
                "account": 100
}

course_body = {
                "title": "string",
                "body": "string",
                "coursetype": "string",
                "author": "string",
                "price": 0
}
