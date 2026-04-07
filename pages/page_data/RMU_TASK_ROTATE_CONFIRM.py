from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import gamedata
from ..bcolors import bcolors
from gamedata.tasks.tasktypes import TASKTYPES

total_score_display = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            gamedata.shared.task_manager.reset_task_list()
            gamedata.shared.task_manager.generate_tasks()
            gamedata.shared.save_to_file("./save_data.json")
            self.next_prompt_id = "RMU_TASK"
        if result.result == "n":
            self.next_prompt_id = "RMU_TASK"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        f"ARE YOU SURE TO ROTATE TASKLIST? EVERY PROGRESS WILL BE LOST\n"
        "...........\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}