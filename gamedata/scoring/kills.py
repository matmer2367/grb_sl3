from utils import IOLoaderClass
from .score import ScoreManager

class KillCountManager(ScoreManager):
    def __init__(self):
        super().__init__()
    
    def set_current_kills(self, n: int):
        self.set_new(n)

class KillCountController(IOLoaderClass):
    SCORE_FACTOR = 100 # SCORE_FACTOR*1 Kill = SCORE PER KILL 
    
    def __init__(self, kill_count_manager: KillCountManager = KillCountManager()):
        self.kc_manager = kill_count_manager
    
    def set_vars_dict(self, data):
        self.kc_manager.set_vars_dict(data["kc_manager"])

    def __dict__(self):
        return {
            "kc_manager": self.kc_manager.__dict__()
        }
    
    def set_old_kills_count(self, n: int):
        '''normally used when new game is started to set pivot starting point for future calculations'''
        self.kc_manager.set_old(n)
    
    def set_current_kills_count(self, n: int):
        self.kc_manager.set_current_kills(n)
    
    def get_current_kills_total(self) -> int:
        '''Used after current kills amount is updated to get the calculated total kills amount'''
        return self.kc_manager.recieve_delta()
    
    def calculate_score_total(self) -> int:
        '''Used after current kills amount is updated to get the calculated total kills score'''
        return self.get_current_kills_total()*self.SCORE_FACTOR