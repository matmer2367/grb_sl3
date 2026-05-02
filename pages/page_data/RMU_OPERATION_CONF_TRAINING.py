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
        usr_input = result.result
        if 13 > usr_input >= 0:
            RMU_OPERATION_CONF_MAIN.active_training_upgrades.append(usr_input)
            self.next_prompt_id = "RMU_OPERATION_CONF_TRAINING"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_list_upgradables() -> str:
    str = ""
    count = 0
    for u in functions.data_iterate_set(RMU_OPERATION_CONF_MAIN.training_upgrades, RMU_OPERATION_CONF_MAIN.TRAINING_UPGRADES_R_LENGHT):
        str += f"[{count}] {u[RMU_OPERATION_CONF_MAIN.TRAINING_UPGRADES_C_NAME].upper()} - ({RMU_OPERATION_CONF_MAIN.TRAINING_UPGRADES_C_RESSOURCE_PRICE})"
        count += 1
        if count == 13:
            continue
    return str

#mandatory
msg = [
    lambda: 
        f"{get_list_upgradables()}"
        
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