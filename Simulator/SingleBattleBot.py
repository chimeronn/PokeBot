import random
import copy
import numpy as np
from Util.MathUtil import MathUtil
from Util.Print import Print
from Simulator.SingleBattleState import SingleBattleState

PRIORITY_CONSTANT = 1e4

class SingleBattleBot:
    def __init__(self):
        # Tune weights here
        pass

    def _get_state_score(self, state):
        bot_team = state.get_team2()
        opponent_team = state.get_team1()

        bot_active_pokemon = bot_team.get_active_pokemon()
        opponent_active_pokemon = opponent_team.get_active_pokemon()

        IS_WON_WEIGHT = 1e2

        IS_LOST_WEIGHT = -1e2

        TEAM_DIFF_WEIGHT = 10

        BOT_ACTIVE_HP_WEIGHT = 5

        OPPONENT_ACTIVE_HP_WEIGHT = -5

        PHYSICAL_VULNERABILITY_WEIGHT = 0 if bot_active_pokemon.get_hp() == 0 else -(1 / bot_active_pokemon.get_hp())

        SPECIAL_VULNERABILITY_WEIGHT = 0 if bot_active_pokemon.get_hp() == 0 else -(1 / bot_active_pokemon.get_hp())

        OPPONENT_PHYSICAL_VULNERABILITY_WEIGHT = 0 if opponent_active_pokemon.get_hp() == 0 else (1 / opponent_active_pokemon.get_hp())

        OPPONENT_SPECIAL_VULNERABILITY_WEIGHT = 0 if opponent_active_pokemon.get_hp() == 0 else (1 / opponent_active_pokemon.get_hp())

        IS_FASTER_WEIGHT = 10

        weights_array = [IS_WON_WEIGHT, IS_LOST_WEIGHT, TEAM_DIFF_WEIGHT, BOT_ACTIVE_HP_WEIGHT, OPPONENT_ACTIVE_HP_WEIGHT, PHYSICAL_VULNERABILITY_WEIGHT, SPECIAL_VULNERABILITY_WEIGHT, OPPONENT_PHYSICAL_VULNERABILITY_WEIGHT, OPPONENT_SPECIAL_VULNERABILITY_WEIGHT, IS_FASTER_WEIGHT]
        weights = np.array(weights_array)

        is_won = opponent_team.get_num_remaining_pokemon() == 0

        is_lost = bot_team.get_num_remaining_pokemon() == 0

        team_diff = bot_team.get_num_remaining_pokemon() - opponent_team.get_num_remaining_pokemon()

        bot_active_hp = bot_active_pokemon.get_hp() / bot_active_pokemon.get_full_hp()

        opponent_active_hp = opponent_active_pokemon.get_hp() / opponent_active_pokemon.get_full_hp()

        opponent_strongest_physical_move_power = 0 if opponent_active_pokemon.get_strongest_physical_move() is None else opponent_active_pokemon.get_strongest_physical_move().get_base_power()
        physical_vulnerability = opponent_active_pokemon.get_physical_attack() / bot_active_pokemon.get_physical_defense() * opponent_strongest_physical_move_power

        opponent_strongest_special_move_power = 0 if opponent_active_pokemon.get_strongest_special_move() is None else opponent_active_pokemon.get_strongest_special_move().get_base_power()
        special_vulnerability = opponent_active_pokemon.get_special_attack() / bot_active_pokemon.get_special_defense() * opponent_strongest_special_move_power

        bot_strongest_physical_move_power = 0 if bot_active_pokemon.get_strongest_physical_move() is None else bot_active_pokemon.get_strongest_physical_move().get_base_power()
        opponent_physical_vulnerability = bot_active_pokemon.get_physical_attack() / opponent_active_pokemon.get_physical_defense() * bot_strongest_physical_move_power

        bot_strongest_special_move_power = 0 if bot_active_pokemon.get_strongest_special_move() is None else bot_active_pokemon.get_strongest_special_move().get_base_power()
        opponent_special_vulnerability = bot_active_pokemon.get_special_attack() / opponent_active_pokemon.get_special_defense() * bot_strongest_special_move_power

        is_faster = MathUtil.signum(bot_active_pokemon.get_speed() - opponent_active_pokemon.get_speed())

        values_array = [is_won, is_lost, team_diff, bot_active_hp, opponent_active_hp, physical_vulnerability, special_vulnerability, opponent_physical_vulnerability, opponent_special_vulnerability, is_faster]
        values = np.array(values_array)

        return np.dot(weights, values)
    
    def _evaluate_state_helper(self, curr_state, depth):
        if depth == 0:
            return self._get_state_score(curr_state), 1

        _, max_score = self.evaluate_state(curr_state, depth)
        return max_score, 1
    
    def evaluate_state(self, curr_state, depth=2, num_times=100):
        # print(depth)
        Print.set_print_on(False)
        bot_team = curr_state.get_team2()
        opponent_team = curr_state.get_team1()

        bot_legal_moves = bot_team.get_legal_moves()
        bot_legal_moves_list = list(bot_legal_moves)

        opponent_legal_moves = opponent_team.get_legal_moves()
        opponent_legal_moves_list = list(opponent_legal_moves)

        bot_active_pokemon = bot_team.get_active_pokemon()
        opponent_active_pokemon = opponent_team.get_active_pokemon()

        max_action_score = float("-inf")
        best_move_number = None

        for bot_move_number in bot_legal_moves_list:
            if bot_move_number > 0 and bot_move_number < 5:
                bot_move = bot_active_pokemon.get_moves()[bot_move_number - 1]
            else:
                # Handle struggle or switch
                pass

            action_score = 0
            possible_sequences_count = 0
            for opponent_move_number in opponent_legal_moves_list:
                opponent_move = opponent_active_pokemon.get_moves()[opponent_move_number - 1]
                selected_moves = []
                selected_moves.append([opponent_move_number, opponent_move.get_priority() * PRIORITY_CONSTANT + opponent_active_pokemon.get_speed()])
                selected_moves.append([bot_move_number, bot_move.get_priority() * PRIORITY_CONSTANT + bot_active_pokemon.get_speed()])

                for _ in range(num_times):
                    test_state = copy.deepcopy(curr_state)
                    test_state.update_state(selected_moves)
                    test_state_score, test_state_possible_sequences = self._evaluate_state_helper(test_state, depth - 1)
                    action_score += test_state_score
                    possible_sequences_count += test_state_possible_sequences
            
            action_score /= possible_sequences_count
            if depth == 2:
                print(action_score)
            max_action_score = max(action_score, max_action_score)
            if max_action_score == action_score:
                best_move_number = bot_move_number
        
        return best_move_number, max_action_score

    def choose_move(self, battle_state):
        best_move_number, best_move_score = self.evaluate_state(battle_state)
        Print.set_print_on(True)
        # print(best_move_score)
        return best_move_number