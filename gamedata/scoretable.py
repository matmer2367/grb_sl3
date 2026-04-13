import random
from gamedata.utils import character, rules
from gamedata.scoretables.ACosmeticTable import MIN_SCORE
from . import scoretables

class ScoreTableDataTemplate:
    def __init__(self):
        scoretable = scoretables.the_hunted.TheHunted()
        self.start_cosmetic_unlock = scoretable.start_cosmetic_unlock
        
        self.score_credits = scoretable.score_credits
        self.computational_scoreboard = scoretable.computational_scoreboard
    
    def create_cosmetics_table(self, data: dict):
        result = {}
        for k, v in data.items():
            result[k] = self.dice_the_cosmetic(v)
        return result
    
    def create_rules_table(self, data: dict):
        # TODO FIX THIS TO COPY DATA OR IT WILL BE MODIFIED UNINTENTIONALLY
        return data
    
    def receive_whole_table_score_credits(self, cosmetics_start: dict) -> dict:
        '''
        Creates a generated copy of the scoreboard
        '''
        table = {}
        for k1, v1 in self.score_credits.items():
            table[k1] = {}
            for k2, v2 in v1.items():
                if k2 == "COSMETIC":
                    table[k1]["COSMETIC"] = self.create_cosmetics_table(v2)
                if k2 == "RULE":
                    table[k1]["RULE"] = self.create_rules_table(v2)
        
        if cosmetics_start is None:
            table[MIN_SCORE]["COSMETIC"] = self.create_cosmetics_table(self.start_cosmetic_unlock[MIN_SCORE]["COSMETIC"])
        else:
            table[MIN_SCORE]["COSMETIC"] = cosmetics_start.copy()
        
        return table
    
    def receive_whole_table_computational_credits(self) -> dict:
        '''
        Creates a generated copy of the computational board table
        '''
        table = {}
        for k1, v1 in self.computational_scoreboard.items():
            table[k1] = {}
            for k2, v2 in v1.items():
                if k2 == "COSMETIC":
                    table[k1]["COSMETIC"] = self.create_cosmetics_table(v2)
                if k2 == "RULE":
                    table[k1]["RULE"] = self.create_rules_table(v2)
        return table
    
    def dice_the_cosmetic(self, cos_list: list) -> int:
        return cos_list[random.randint(0, cos_list.__len__()-1)]

shared_temp = ScoreTableDataTemplate()

class ScoreTableDataResult:
    def __init__(self, cosmetics_start: dict):
        self.score_credits = shared_temp.receive_whole_table_score_credits(cosmetics_start)
        self.computational_scoreboard = shared_temp.receive_whole_table_computational_credits()
    
    def get_cosmetics_start(self) -> dict:
        return self.score_credits[MIN_SCORE]["COSMETIC"].copy()