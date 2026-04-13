from utils import IOLoaderClass
# Upcoming scoretypes:
# - Assassin score (Headshots)
# - Fighter score (Kills general)
# - Civil score (Freeing housing bases, freeing rebels, playing the hero, getting police badge as unlocking)
# - Innovation score (For unlocking drone, silencer, laser)
# - Construction score (unlocking explosives)

class ScoreManager(IOLoaderClass):
    def __init__(self):
        self.new = 0
        self.old = 0
        self.total = 0
    
    def set_vars_dict(self, data: dict):
        self.new = data["new"]
        self.old = data["old"]
        self.total = data["total"]

    def __dict__(self):
        return {
            "new": self.new,
            "old": self.old,
            "total": self.total
        }
    
    def set_old(self, n: int):
        self.old = n
    
    def set_new(self, n: int):
        self.new = n
    
    def recieve_delta(self):
        return self.new - self.old
    
    def add_to_total(self, n: int):
        self.total += n

    def reset(self):
        self.new = 0
        self.old = 0
        self.total = 0

class ScoreController(IOLoaderClass):
    def __init__(self, score_manager: ScoreManager = ScoreManager()):
        self.score_manager = score_manager
        self.delta_multiplicator = 1
        self.buffer_score = 0
    
    def set_vars_dict(self, data: dict):
        self.score_manager.set_vars_dict(data["score_manager"])
        self.delta_multiplicator = data["delta_multiplicator"]
        self.buffer_score = data["buffer_score"]

    def __dict__(self):
        return {
            "score_manager": self.score_manager.__dict__(),
            "delta_multiplicator": self.delta_multiplicator,
            "buffer_score": self.buffer_score
        }
    
    def get_total(self) -> int:
        '''returns total credits. Used after the update(old, new) method'''
        return self.score_manager.total
    
    def add_to_buffer_score(self, amount: int):
        self.buffer_score += amount

    def reset_buffer_score(self):
        self.buffer_score = 0

    def recieve_delta(self) -> int:
        '''returns the current delta. Used after the update(old, new) method, to read what delta amount is currently signed'''
        return self.score_manager.recieve_delta()
    
    def update(self, old: int, new: int) -> int:
        '''for tracking credits difference before and after selling ressources. Adds delta to total'''
        self.score_manager.set_old(old)
        self.score_manager.set_new(new)
        d = int((self.score_manager.recieve_delta() + self.buffer_score) * self.delta_multiplicator)
        self.score_manager.add_to_total(d)
    
    def reset(self):
        self.score_manager.reset()
