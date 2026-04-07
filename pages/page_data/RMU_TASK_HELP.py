from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import gamedata
from ..bcolors import bcolors
from gamedata.tasks.tasktypes import TASKTYPES

total_score_display = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_TASK"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_help_text():
    str = ""
    for id in range(TASKTYPES.LAST_TASK_TYPE_ID+1):
        str += f"{bcolors.YELLOW}{TASKTYPES.string_names[id]}{bcolors.ENDC}" + ": \n"
        str += TASKTYPES.string_description[id] + "\n"
    return str

#mandatory
msg = [
    lambda:
        f"{get_help_text()}"
        "...........\n"
        "PRESS R TO RETURN"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}