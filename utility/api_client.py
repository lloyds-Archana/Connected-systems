import requests
import random

def create_pet(url):
    pet_id = random.randint(1000, 9999)
    payload = {
        "id": pet_id,
        "name": f"pet_{pet_id}",
        "status": "available"
    }

    response = requests.post(f"{url}/pet", json=payload)
    response.raise_for_status()
    return response.json()