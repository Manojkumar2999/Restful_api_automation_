import uuid

def generate_user_data():
    return {
        "username": f"user_{uuid.uuid4().hex[:6]}",
        "email": f"email_{uuid.uuid4().hex[:6]}@test.com",
        "password": "123456"
    }
