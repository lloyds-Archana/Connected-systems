import requests
import random

BASE_URL = "https://petstore.swagger.io/v2"


def create_pet():
    pet_id = random.randint(1000, 9999)
    payload = {
        "id": pet_id,
        "name": f"pet_{pet_id}",
        "status": "available"
    }

    response = requests.post(f"{BASE_URL}/pet", json=payload)
    response.raise_for_status()
    return response.json()