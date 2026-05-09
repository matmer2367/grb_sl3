# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
import localdata
# Nice to have
from ..bcolors import bcolors
from gamedata import region

registered_region = -1

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OUTPOST_OVERVIEW"

    def handleOptionInput(self, result: UserInputResult):
        global registered_region
        usr_in = result.result
        if region.data.__len__() // region.R_LENGTH > usr_in >= 0:
            registered_region = usr_in
            self.next_prompt_id = "RMU_OUTPOST_REGISTER_2"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_regions_list():
    str = ""
    count = 0
    for r in functions.data_iterate_set(region.data, region.R_LENGTH):
        str += f"[{count}] {r[region.C_NAME].upper()}\n"
        count += 1
    return str

#mandatory
msg = [
    lambda: 
        "SELECT REGION:\n"
        "----------------------------------\n"
        f"{get_regions_list()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}