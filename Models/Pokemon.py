import requests
import pandas as pd
from Models.Type import Type
from Models.Move import Move
from Models.Type import get_encoded_type
from Models.StatusCondition import StatusCondition

BASE_URL = "https://pokeapi.co/api/v2/"

def get_pokemon_stats(pokemon_name):
    url = f"{BASE_URL}pokemon/{pokemon_name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        stats = {stat['stat']['name']: stat['base_stat'] for stat in data['stats']}
        return stats
    else:
        print(f"Failed to retrieve data: {response.status_code}")
        return None
    
def get_pokemon_type(pokemon_name):
    url = f"{BASE_URL}pokemon/{pokemon_name}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        types = []
        for type_data in data['types']:
            types.append(type_data['type']['name'])
        return types
    else:
        print(f"Failed to retrieve data: {response.status_code}")
        return None
    
class Pokemon:
    def __init__(self, name):
        self.name = name
        self.moves = None
        self.fainted = False
        stats = get_pokemon_stats(name)
        if stats is not None:
            self.base_hp = stats.get('hp', 0)
            self.base_attack = stats.get('attack', 0)
            self.base_defense = stats.get('defense', 0)
            self.base_sp_attack = stats.get('special-attack', 0)
            self.base_sp_defense = stats.get('special-defense', 0)
            self.base_speed = stats.get('speed', 0)
            self.real_hp = self.base_hp + 60
            self.real_attack = self.base_attack + 5
            self.real_defense = self.base_defense + 5
            self.real_sp_attack = self.base_sp_attack + 5
            self.real_sp_defense = self.base_sp_defense + 5
            self.real_speed = self.base_speed + 5
            self.current_hp = self.real_hp
        else:
            raise ValueError(f"Could not retrieve stats for {name}")
        
        types = get_pokemon_type(name)
        if types is not None:
            self.type1 = get_encoded_type(types[0])
            if len(types) == 2:
                self.type2 = get_encoded_type(types[1])
            else:
                self.type2 = None
        else:
            raise ValueError(f"Could not retrieve types for {name}")
        
        self.status_condition = 0
    
    def get_name(self):
        return self.name
    
    def get_type1(self):
        return self.type1
    
    def get_type2(self):
        return self.type2
    
    def init_moves(self, moves):
        if len(moves) > 4:
            raise ValueError("A Pokemon can only have up to 4 moves")
        
        my_moves = []
        for move in moves:
            my_moves.append(Move(move))
        self.moves = my_moves
    
    def get_moves(self):
        if self.moves is None:
            raise ValueError(f"Moves not initialized for {self.name}")
        return self.moves
    
    def get_strongest_physical_move(self):
        if self.moves is None:
            raise ValueError(f"Moves not initialized for {self.name}")
        
        best_move_power = 0
        best_move = None
        for move in self.moves:
            if move.get_base_power() > best_move_power and move.get_category() == "physical":
                best_move = move
                best_move_power = move.get_base_power()
        return best_move
    
    def get_strongest_special_move(self):
        if self.moves is None:
            raise ValueError(f"Moves not initialized for {self.name}")
        
        best_move_power = 0
        best_move = None
        for move in self.moves:
            if move.get_base_power() > best_move_power and move.get_category() == "special":
                best_move = move
                best_move_power = move.get_base_power()
        return best_move
    
    def get_hp(self):
        return self.current_hp
    
    def get_full_hp(self):
        return self.real_hp
    
    def get_physical_attack(self):
        attack = self.real_attack
        if self.status_condition == StatusCondition.BURN:
            attack *= 0.5
        return attack
    
    def get_special_attack(self):
        return self.real_sp_attack
    
    def get_physical_defense(self):
        return self.real_defense
    
    def get_special_defense(self):
        return self.real_sp_defense
    
    def get_speed(self):
        speed = self.real_speed
        if self.status_condition == StatusCondition.PARALYSIS:
            speed *= 0.5
        return speed
    
    def is_fainted(self):
        return self.fainted
    
    def change_hp(self, value):
        self.current_hp = min(self.real_hp, max(0, self.current_hp + value))
        if self.current_hp == 0:
            self.fainted = True