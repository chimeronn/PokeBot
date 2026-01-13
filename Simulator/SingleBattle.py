import requests
import json
import math
import pandas as pd
from Models.SingleBattleTeam import SingleBattleTeam
from Models.PokemonList import PokemonList
from Simulator.SingleBattleState import SingleBattleState
from Simulator.SingleBattleBot import SingleBattleBot
from Util.Print import Print

PRIORITY_CONSTANT = 1e4

team1 = ["Chansey"]
team2 = ["Kingambit"]

moves1 = [["Tackle", "Giga-impact", "None", "None"]]
moves2 = [["Extreme-speed", "Giga-impact", "None", "None"]]

PokemonList.init_pokemon_list()

team1 = SingleBattleTeam(team1, moves1)
team2 = SingleBattleTeam(team2, moves2)

curr_state = SingleBattleState(team1, team2)

legal_moves = team1.get_legal_moves()
legal_moves_list = sorted(list(legal_moves))

team1_active = team1.get_active_pokemon()
team2_active = team2.get_active_pokemon()

bot = SingleBattleBot()

Print.conditional_print(f"Go {team1_active.get_name()}")
Print.conditional_print(f"Opponent sends out {team2_active.get_name()}", end="\n\n")

Print.conditional_print(f"Your {team1_active.get_name()}: {team1_active.get_hp()}/{team1_active.get_full_hp()} HP")
Print.conditional_print(f"Opponent's {team2_active.get_name()}: {team2_active.get_hp()}/{team2_active.get_full_hp()} HP", end="\n\n")

while not curr_state.is_done():
    registered_moves = []
    Print.conditional_print("Choose a move:")

    for move in legal_moves_list:
        if move == 0:
            Print.conditional_print(f"{move}) Switch")
        elif move > 0 and move < 5:
            Print.conditional_print(f"{move}) {team1.get_active_pokemon().get_moves()[move - 1].get_name()}")
        elif move == 5:
            Print.conditional_print(f"{move}) Struggle")

    selected_move_number = None
    while selected_move_number is None:
        user_input = input()
        try:
            user_input = int(user_input)
            if user_input in legal_moves:
                selected_move_number = user_input
                break
            else:
                Print.conditional_print("That is not a valid move!")
        except ValueError:
            Print.conditional_print("That is not a valid move!")

    bot_move_number = bot.choose_move(curr_state)

    selected_move = team1_active.get_moves()[selected_move_number - 1]
    bot_move = team2_active.get_moves()[bot_move_number - 1]

    registered_moves.append([selected_move_number, selected_move.get_priority() * PRIORITY_CONSTANT + team1_active.get_speed()])
    registered_moves.append([bot_move_number, bot_move.get_priority() * PRIORITY_CONSTANT + team2_active.get_speed()])

    curr_state.update_state(registered_moves)

    Print.conditional_print(f"\nYour {team1_active.get_name()}: {math.ceil(team1_active.get_hp())}/{team1_active.get_full_hp()} HP")
    Print.conditional_print(f"Opponent's {team2_active.get_name()}: {math.ceil(team2_active.get_hp())}/{team2_active.get_full_hp()} HP", end="\n\n")

# while not curr_state.is_done():
#     pass