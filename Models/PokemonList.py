import requests
import pandas as pd

class PokemonList:
    pokemon_list = None

    @staticmethod
    def init_pokemon_list():
        if PokemonList.pokemon_list is None:
            PokemonList.pokemon_list = pd.read_json("pokemon_data.json")
            PokemonList.pokemon_list = pd.json_normalize(PokemonList.pokemon_list["results"])
    
    @staticmethod
    def get_pokemon_list():
        if PokemonList.pokemon_list is None:
            PokemonList.init_pokemon_list()
        return PokemonList.pokemon_list
    
    @staticmethod
    def get_pokemon_url(pokemon_name):
        pokemon_list = PokemonList.get_pokemon_list()
        url = pokemon_list.loc[pokemon_list["name"] == pokemon_name, "url"].iloc[0]
        return url