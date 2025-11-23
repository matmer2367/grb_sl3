from utils import IOLoaderClass
from .unlockings_data_comparer import UnlockingsAndAssignedDataComparer
from .scoretable import ScoreTableDataResult
from .scoring.kills import KillCountController
from .scoring.score import ScoreController
from .unlockings_data.data import UnlockingsAndAssignedData
from .unlockings_data.provider import UnlockingsDataProvider

class ScoringMechanism(IOLoaderClass):
    def __init__(self):
        self.score_controller = ScoreController()
        self.killscore_controller = KillCountController()
        self.unlockings_data_provider = UnlockingsDataProvider(self.score_controller, self.killscore_controller)
        self.current_score_table = ScoreTableDataResult(None)
    
    def set_vars_dict(self, data: dict):
        self.score_controller.set_vars_dict(data["score_controller"])
        self.killscore_controller.set_vars_dict(data["killscore_controller"])
        self.unlockings_data_provider = UnlockingsDataProvider(self.score_controller, self.killscore_controller)
        self.current_score_table = ScoreTableDataResult(data["start_cosmetics_score_table"])
    
    def __dict__(self):
        return {
            "score_controller": self.score_controller.__dict__(),
            "killscore_controller": self.killscore_controller.__dict__(),
            "start_cosmetics_score_table": self.current_score_table.get_cosmetics_start()
        }
    
    def update_score(self, old_score: int, new_score: int):
        self.score_controller.update(old_score, new_score)
    
    def get_score_total(self) -> int:
        return self.score_controller.get_total()
    
    def set_killcount_pivot(self, count: int):
        self.killscore_controller.set_old_kills_count(count)
    
    def set_current_kills_count(self, count: int):
        self.killscore_controller.set_current_kills_count(count)
    
    def get_killcount_total(self) -> int:
        return self.killscore_controller.get_current_kills_total()
    
    def get_killcount_score(self) -> int:
        return self.killscore_controller.calculate_score_total()
    
    def recreate_new_score_table(self):
        '''creates a new score table'''
        self.current_score_table = ScoreTableDataResult(None)
    
    def recieve_unlockings(self) -> UnlockingsAndAssignedData:
        '''updates the unlockings data according to the current score and returns it'''
        self.unlockings_data_provider.update_current_raw_unlockings(self.current_score_table)
        return self.unlockings_data_provider.recieve_current_unlockings_data()

class UnlockingsDataStack:
    def __init__(self):
        self.comparer = UnlockingsAndAssignedDataComparer()
    
    def push(self, data: UnlockingsAndAssignedData):
        self.comparer.set_before(self.comparer.after)
        self.comparer.set_after(data)

    def recieve_last_changes(self):
        if self.comparer.before is None:
            return None
        return self.comparer.compare()