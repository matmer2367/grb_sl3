from .task_manager import TaskManager
from utils import IOLoaderClass
from .unlockings_data.data import UnlockingsAndAssignedData
from .scoring_mechanism import ScoringMechanism, UnlockingsDataStack

class GameData(IOLoaderClass):
    def __init__(self):
        self.score_mechanism = ScoringMechanism()
        self.unlock_data_stack = UnlockingsDataStack()
        self.task_manager = TaskManager()

        self.multiplicator = 1
        self.temp_old_score = 0
        self.temp_new_score = 0
        
        self.score_highscore = 0
        self.kill_amount_pivot_is_set = False
        self.marked_as_dead = False

        self.unlocking_changes = None
        self.unlocking_data = None
        self.update_next_unlocking_changes()
    
    def set_vars_dict(self, data: dict):
        self.score_mechanism.set_vars_dict(data["score_mechanism"])
        self.unlock_data_stack = UnlockingsDataStack()
        self.task_manager.set_vars_dict(data["task_manager"])

        self.temp_old_score = data["temp_old_score"]
        self.temp_new_score = data["temp_new_score"]
        self.marked_as_dead = data["marked_as_dead"]

        self.score_highscore = data["score_highscore"]
        self.kill_amount_pivot_is_set = data["kill_amount_pivot_is_set"]
        
        self.unlocking_changes = None
        self.update_next_unlocking_changes()
        self.unlocking_data.set_vars_dict(data["unlocking_data"])
    
    def __dict__(self):
        return {
            "score_mechanism": self.score_mechanism.__dict__(),
            "temp_old_score": self.temp_old_score,
            "temp_new_score": self.temp_new_score,
            "marked_as_dead": self.marked_as_dead,
            "score_highscore": self.score_highscore,
            "kill_amount_pivot_is_set": self.kill_amount_pivot_is_set,
            "unlocking_data": self.unlocking_data.__dict__(),
            "task_manager": self.task_manager.__dict__()
        }
    
    def _update_score(self):
        self.score_mechanism.update_score(self.temp_old_score, self.temp_new_score)
    
    def set_old_score(self, old_score: int):
        self.temp_old_score = old_score
    
    def set_new_score(self, new_score: int):
        self.temp_new_score = new_score
        self.score_mechanism.update_score(self.temp_old_score, self.temp_new_score)
        self.score_highscore = max(self.get_score_total(), self.score_highscore)
    
    def set_mark_as_dead(self, status: bool):
        self.marked_as_dead = status

    def add_buffer_score(self, amount: int):
        self.score_mechanism.score_controller.add_to_buffer_score(amount)
    
    def reset_buffer_score(self):
        self.score_mechanism.score_controller.reset_buffer_score()

    def get_buffer_score(self) -> int:
        return self.score_mechanism.score_controller.buffer_score

    def get_highscore(self) -> int:
        return self.score_highscore
    
    def is_kill_amount_pivot_set(self) -> bool:
        return self.kill_amount_pivot_is_set
    
    def get_score_total(self) -> int:
        return self.score_mechanism.get_score_total()
    
    def set_killcount_pivot(self, count: int):
        self.score_mechanism.set_killcount_pivot(count)
        self.set_current_kills_count(count)
        self.kill_amount_pivot_is_set = True
    
    def set_current_kills_count(self, count: int):
        self.score_mechanism.set_current_kills_count(count)
    
    def get_killcount_total(self) -> int:
        return self.score_mechanism.get_killcount_total()
    
    def get_killcount_score(self) -> int:
        return self.score_mechanism.get_killcount_score()
    
    def recreate_new_score_table(self):
        self.score_mechanism.recreate_new_score_table()

    def update_next_unlocking_changes(self):
        self.unlocking_data = self.score_mechanism.recieve_unlockings()
        self.unlock_data_stack.push(self.unlocking_data)
        self.unlocking_changes = self.unlock_data_stack.recieve_last_changes()

shared = GameData()