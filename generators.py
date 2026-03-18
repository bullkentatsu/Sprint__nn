import uuid


def generate_email():
    return f"autotest_{uuid.uuid4().hex[:10]}@mail.ru"