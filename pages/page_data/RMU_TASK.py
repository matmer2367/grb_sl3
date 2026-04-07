from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import gamedata
from ..bcolors import bcolors
from . import RMU_TASK_ACCOMPLISHED_NOTICE

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "h":
            self.next_prompt_id = "RMU_TASK_HELP"
        if result.result == "t":
            self.next_prompt_id = "RMU_TASK_ROTATE_CONFIRM"
        

    def handleOptionInput(self, result: UserInputResult):
        gamedata.shared.task_manager.incr_task_accomplished_amnt(result.result)
        if gamedata.shared.task_manager.all_tasks_are_accomplished():
            total_score = gamedata.shared.task_manager.get_total_score_reward()
            RMU_TASK_ACCOMPLISHED_NOTICE.total_score_display = total_score
            gamedata.shared.add_buffer_score(total_score)
            gamedata.shared.task_manager.incr_level()
            gamedata.shared.task_manager.reset_task_list()
            gamedata.shared.task_manager.generate_tasks()
            self.next_prompt_id = "RMU_TASK_ACCOMPLISHED_NOTICE"
        else:
            self.next_prompt_id = "RMU_TASK"
        gamedata.shared.save_to_file("./save_data.json")
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def create_task_string_list():
    str = ""
    for i in range(gamedata.shared.task_manager.tasks.__len__()):
        task_str = gamedata.shared.task_manager.tasks[i].get_task_text()
        if not gamedata.shared.task_manager.tasks[i].is_accomplished():
            str += f"[{i}]" + " " + task_str + "\n"
        else:
            str += f"[{i}]" + bcolors.GREEN + " " + task_str + bcolors.ENDC + "\n"
    return str

#mandatory
msg = [
    lambda:
        f"CURRENT TASKS:\n"
        "...........\n"
        f"{create_task_string_list()}"
        "...........\n"
        f"TOTAL AMOUNT OF SCORE REWARD: {gamedata.shared.task_manager.get_total_score_reward()}\n"
        "...........\n"
        "TYPE IN INDEX TO INCREASE"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.ROTATE,
            console_prompt.templates.PromptKeyOptionsTemplate.HELP
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}