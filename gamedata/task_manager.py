from .tasks import tasktypes
from .enemy_types import enemy_types
from utils.IOLoaderClass import IOLoaderClass
import random

# IF ALL TASKS ARE FINISHED THEN NEW ONES ARE GENERATED
MIN_TASK_GEN = 3
MAX_TASK_GEN = 5

class Task(IOLoaderClass):
    def __init__(self, task_type_id: int, enemy_type_id: int, amount: int):
        self.task_type_id = task_type_id
        self.enemy_type_id = enemy_type_id
        self.amount = amount if tasktypes.TASKTYPES.includes_amount[task_type_id] else 1
        self.accomplished_amount = 0
    
    def set_vars_dict(self, data: dict):
        self.task_type_id = data["task_type_id"]
        self.enemy_type_id = data["enemy_type_id"]
        self.amount = data["amount"]
        self.accomplished_amount = data["accomplished_amount"]
    
    def __dict__(self) -> dict:
        return {
            "task_type_id": self.task_type_id,
            "enemy_type_id": self.enemy_type_id,
            "amount": self.amount,
            "accomplished_amount": self.accomplished_amount
        }

    def get_score_reward(self) -> int:
        if self.task_type_id == tasktypes.TASKTYPES.KILL:
            return int(enemy_types.ENEMYTYPES.credits_per_kill[self.enemy_type_id] * self.amount)
        elif self.task_type_id == tasktypes.TASKTYPES.ARREST:
            return int(enemy_types.ENEMYTYPES.credits_per_arrest[self.enemy_type_id] * self.amount)
        elif self.task_type_id == tasktypes.TASKTYPES.FIND_SHELTER:
            return int(tasktypes.TASKTYPES.shelter_base_score_reward)

    def get_task_text(self) -> str:
        text = tasktypes.TASKTYPES.task_text[self.task_type_id]
        text = text.replace("$1", f"{self.amount}")
        text = text.replace("$2", enemy_types.ENEMYTYPES.string_names[self.enemy_type_id])
        return text+f" [{self.accomplished_amount}] - +{self.get_score_reward()} SCORE"

    def incr_accomplished_amount(self):
        self.accomplished_amount += 1

    def reset_accomplished_amount(self):
        self.accomplished_amount = 0

    def get_hash(self) -> str:
        return f"{self.task_type_id},{self.enemy_type_id}"

    def is_accomplished(self) -> bool:
        return self.accomplished_amount >= self.amount

class TaskManager(IOLoaderClass):
    def __init__(self):
        self.tasks = []
        self.current_lvl = 1
    
    def set_vars_dict(self, data: dict):
        for t in data["tasks"]:
            new_task = Task(0,0,0)
            new_task.set_vars_dict(t)
            self.tasks.append(new_task) 
            
        self.current_lvl = data["current_lvl"]
    
    def __dict__(self) -> dict:
        return {
            "tasks": [t.__dict__() for t in self.tasks],
            "current_lvl": self.current_lvl
        }

    def _get_task_hash_list(self) -> list:
        return [t.get_hash() for t in self.tasks]

    def _get_generation_weights(self) -> dict:
        res = {}
        for k in tasktypes.TASKTYPES.rand_gen_weight.keys():
            res[k] = int(tasktypes.TASKTYPES.rand_gen_weight[k] + tasktypes.TASKTYPES.rand_gen_weight_per_lvl[k] * (self.current_lvl - 1))
        return res

    def _calc_sum_of_generation_weights(self, data: dict) -> int:
        sum = 0
        for k in data.keys():
            sum += data[k]
        return sum

    def _random_tasktype_id(self) -> int:
        gen_weights = self._get_generation_weights()
        total_num = self._calc_sum_of_generation_weights(gen_weights)
        number = random.randint(1, total_num)

        for k in gen_weights.keys():
            weight = gen_weights[k]
            if number <= weight:
                return k
            else:
                number -= weight

    def _random_task_enemy_type_id(self) -> int:
        enemy_type_amount = enemy_types.ENEMYTYPES.amount_per_lvl.__len__()
        rand_index = random.randint(0, enemy_type_amount-1)

        incr = 0
        for k in enemy_types.ENEMYTYPES.amount_per_lvl.keys():
            if rand_index == incr:
                return k
            incr += 1

    def _random_amount_task(self, enemy_type_id: int) -> int:
        min = enemy_types.ENEMYTYPES.amount_per_lvl[enemy_type_id][0]
        max = enemy_types.ENEMYTYPES.amount_per_lvl[enemy_type_id][1]
        return random.randint(int(min + (self.current_lvl-1) * enemy_types.ENEMYTYPES.lvl_modificator[enemy_type_id]), int(max + (self.current_lvl-1) * enemy_types.ENEMYTYPES.lvl_modificator[enemy_type_id]))

    def generate_task(self) -> Task:
        task_type = self._random_tasktype_id()
        enemy_type_id = self._random_task_enemy_type_id()
        amount = self._random_amount_task(enemy_type_id)
        return Task(task_type, enemy_type_id, amount)

    def incr_task_accomplished_amnt(self, index: int):
        if index >= self.tasks.__len__() or index < 0:
            return
        if not self.tasks[index].is_accomplished():
            self.tasks[index].incr_accomplished_amount()

    def incr_level(self):
        self.current_lvl += 1

    def reset_level(self):
        self.current_lvl = 1

    def reset_task_list(self):
        self.tasks.clear()

    def get_total_score_reward(self):
        sum = 0
        for task in self.tasks:
            sum += task.get_score_reward()
        return sum

    def all_tasks_are_accomplished(self) -> bool:
        for t in self.tasks:
            if not t.is_accomplished():
                return False
        return True

    def generate_tasks(self):
        amount_of_tasks = random.randint(MIN_TASK_GEN, MAX_TASK_GEN)
        count = 0
        while count < amount_of_tasks:
            task = self.generate_task()
            if not task.get_hash() in self._get_task_hash_list():
                self.tasks.append(task)
                count += 1