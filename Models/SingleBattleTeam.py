import random
from Models.Move import Move
from Models.Pokemon import Pokemon
from Models.LegalMoves import LegalMoves
from Util.Print import Print
from Simulator.TypeChart import TypeChart

MAX_NUM_POKEMON = 6

class SingleBattleTeam:
    def __init__(self, pokemon, moves):
        if len(pokemon) > MAX_NUM_POKEMON or len(pokemon) == 0:
            raise ValueError("A team must have between 1 and 6 Pokemon.")
        self.pokemon = [Pokemon(p) for p in pokemon]
        self.active_pokemon = self.pokemon[0]
        self.nonactive_pokemon = self.pokemon[1:]
        self.fainted_pokemon = []
        self.num_pokemon_remaining = len(pokemon)

        pokemon_num = 0
        for pokemon in self.pokemon:
            pokemon.init_moves(moves[pokemon_num])
            pokemon_num += 1
    
    def handle_faint(self):
        self.num_pokemon_remaining -= 1
        self.fainted_pokemon.append(self.active_pokemon)
        # self.active_pokemon = None

    def get_num_remaining_pokemon(self):
        return self.num_pokemon_remaining
    
    def get_active_pokemon(self):
        return self.active_pokemon
    
    def get_legal_moves(self):
        legal_moves = set()
        if self.num_pokemon_remaining > 1:
            legal_moves.add(LegalMoves.SWITCH)

        move_number = 1
        for move in self.active_pokemon.get_moves():
            if move.get_id() != 0 and move.get_pp() > 0:
                legal_moves.add(move_number)
            move_number += 1
        
        if len(legal_moves) == 0:
            legal_moves.add(LegalMoves.STRUGGLE)

        return legal_moves
    
    def get_raw_damage(self, move_base_power, user_atk, target_def, level):
        return ((((((2 * level) / 5) + 2) * move_base_power * user_atk / target_def) / 50) + 2)
    
    def is_critical_hit(self, critical_hit_stage = 0):
        critical_hit_probability = 1 / 24

        rand = random.random()
        if rand < critical_hit_probability:
            Print.conditional_print("A critical hit!")
            return 1.5
        else:
            return 1
    
    def get_random_factor(self):
        return random.randint(85, 100) / 100
    
    def get_type_effectiveness(self, move_number, opponent):
        active_pokemon = self.active_pokemon
        moves = active_pokemon.get_moves()
        selected_move = moves[move_number - 1]

        move_type = selected_move.get_type()
        opponent_type1 = opponent.get_active_pokemon().get_type1()
        opponent_type2 = opponent.get_active_pokemon().get_type2()

        multiplier = TypeChart.get_type_chart()[move_type][opponent_type1]

        if opponent_type2 is not None:
            multiplier *= TypeChart.get_type_chart()[move_type][opponent_type2]
        
        if multiplier >= 2:
            Print.conditional_print("It's super effective!")
        elif multiplier == 0:
            Print.conditional_print(f"It doesn't affect {opponent.get_active_pokemon().get_name()}...")
        elif multiplier < 1:
            Print.conditional_print("It's not very effective...")
        return multiplier
    
    def get_real_damage(self, move_base_power, user_atk, target_def, level=50):
        return self.get_raw_damage(move_base_power, user_atk, target_def, level) * self.is_critical_hit() * self.get_random_factor()
    
    def move_calculator(self, move_number, opponent):
        active_pokemon = self.active_pokemon
        opponent_active_pokemon = opponent.get_active_pokemon()
        moves = active_pokemon.get_moves()
        selected_move = moves[move_number - 1]

        real_damage = 0
        if selected_move.get_category() == "physical":
            real_damage = self.get_real_damage(selected_move.get_base_power(), active_pokemon.get_physical_attack(), opponent_active_pokemon.get_physical_defense())
        elif selected_move.get_category() == "special":
            real_damage =  self.get_real_damage(selected_move.get_base_power(), active_pokemon.get_special_attack(), opponent_active_pokemon.get_special_defense())
        elif selected_move.get_category() == "status":
            pass

        real_damage *= self.get_type_effectiveness(move_number, opponent)

        opponent_active_pokemon.change_hp(-1 * real_damage)

        # Handle Secondary effects

    def use_move(self, move_number, opponent):
        pokemon = self.active_pokemon

        if move_number == LegalMoves.SWITCH:
            pass
        else:
            Print.conditional_print(f"{pokemon.get_name()} used {pokemon.get_moves()[move_number - 1].get_name()}!")
            selected_move = pokemon.get_moves()[move_number - 1]
            move_accuracy = selected_move.get_accuracy()

            if random.random() > move_accuracy / 100:
                Print.conditional_print(f"{opponent.get_active_pokemon().get_name()} avoided the attack!")
                return
            self.move_calculator(move_number, opponent)