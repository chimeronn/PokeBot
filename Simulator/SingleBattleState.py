import random
from Util.Print import Print
from Models.SingleBattleTeam import SingleBattleTeam

class SingleBattleState:
    def __init__(self, team1, team2):
        self.team1 = team1
        self.team2 = team2

    def get_team1(self):
        return self.team1
    
    def get_team2(self):
        return self.team2
    
    def is_done(self):
        return self.team1.get_num_remaining_pokemon() == 0 or self.team2.get_num_remaining_pokemon() == 0
    
    def handle_faint(self, team):
        pokemon = team.get_active_pokemon()
        if pokemon.is_fainted():
            team.handle_faint()
            Print.conditional_print(f"{pokemon.get_name()} fainted")
            # Handle switching
            return True
        return False
    
    def update_state(self, registered_moves):
        if self.is_done():
            return
        move1_number = registered_moves[0][0]
        move1_priority = registered_moves[0][1]

        move2_number = registered_moves[1][0]
        move2_priority = registered_moves[1][1]


        # Handle speed tie
        if move1_priority == move2_priority:
            rand = random.randint(1, 2)
            if rand == 1:
                move1_priority += 1
            else:
                move2_priority += 1

        if move1_priority > move2_priority:
            self.team1.use_move(move1_number, self.team2)
            if self.handle_faint(self.team2):
                return
            self.team2.use_move(move2_number, self.team1)
            self.handle_faint(self.team1)
        else:
            self.team2.use_move(move2_number, self.team1)
            if self.handle_faint(self.team1):
                return
            self.team1.use_move(move1_number, self.team2)
            self.handle_faint(self.team2)