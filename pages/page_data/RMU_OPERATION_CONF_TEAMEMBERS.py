# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
from gamedata import region, teammates
import localdata
# Nice to have
from ..bcolors import bcolors
from . import RMU_OPERATION_CONF_MAIN

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OPERATION_CONF_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_teamembers_screen() -> str:
    str = ""
    count = 0
    for tm in functions.data_iterate_set(teammates.data, teammates.R_LENGTH):
        if count not in RMU_OPERATION_CONF_MAIN.teammates_included:
            str += f"[{count}] {tm[teammates.C_NAME].upper()}: REQRUIT - (CNTR:200:CL:80)\n"
        count += 1
    return str


#mandatory
msg = [
    lambda: 
        f"{get_teamembers_screen()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.OneDigitCondition()]}