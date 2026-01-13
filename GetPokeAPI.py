import requests
import json

BASE_URL = "https://pokeapi.co/api/v2/"

def get_pokemon_data():
    url = f"{BASE_URL}pokemon?limit=-1/"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        with open("pokemon_data.json", "w") as file:
            json.dump(data, file, indent=4)
    else:
        print(f"Failed to retrieve data: {response.status_code}")

def get_move_data():
    url = f"{BASE_URL}move?limit=-1/"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        with open("move_data.json", "w") as file:
            json.dump(data, file, indent=4)
    else:
        print(f"Failed to retrieve data: {response.status_code}")

get_pokemon_data()
get_move_data()