# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
import localdata
# Nice to have
from ..bcolors import bcolors
from gamedata import region

registered_outpost_name = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OUTPOST_REGISTER_1"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        global registered_outpost_name
        usr_in = result.result.upper()
        registered_outpost_name = usr_in
        self.next_prompt_id = "RMU_OUTPOST_REGISTER_3"
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda: 
        "TYPE IN NAME OF OUTPOST (EXACT):"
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
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.StringCondition()]}