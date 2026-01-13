import requests
from Models.Type import get_encoded_type

BASE_URL = "https://pokeapi.co/api/v2/move/"

def get_move_data(move_name):
    url = f"{BASE_URL}{move_name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        raise ValueError(f"Failed to retrieve data for move {move_name}: {response.status_code}")
    
class Move:
    def __init__(self, name):
        # self.id = id
        self.name = name
        if name != "None":
            move_data = get_move_data(name)
            self.id = move_data.get("id", 0)
            self.base_power = move_data.get("power", 0)
            self.type = get_encoded_type(move_data.get("type", {}).get("name", ""))
            self.accuracy = move_data.get("accuracy", 0)
            self.pp = move_data.get("pp", 0)
            self.category = move_data.get("damage_class", {}).get("name", "")
            self.priority = move_data.get("priority", 0)
        else:
            self.id = 0
            self.base_power = 0
            self.type = "None"
            self.accuracy = 0
            self.pp = 0
            self.category = "None"
            self.priority = 0

        # self.base_power = base_power
        # self.type = type
        # self.accuracy = accuracy
        # self.pp = pp
        # self.category = category
        # self.priority = priority
    
    def get_id(self):
        return self.id
    
    def get_name(self):
        return self.name
    
    def get_base_power(self):
        return self.base_power
    
    def get_type(self):
        return self.type
        
    def get_accuracy(self):
        return self.accuracy
    
    def get_pp(self):
        return self.pp
    
    def get_category(self):
        return self.category
    
    def get_priority(self):
        return self.priority