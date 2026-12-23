from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from ..bcolors import bcolors
from . import REGISTER_HEADSHOTS_PIVOT

next_id = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        pass

    def handleOptionInput(self, result: UserInputResult):
        localdata.kills_pivot = result.result
        localdata.kills_current = result.result
        localdata.kills_pivot_is_set = True

        if not localdata.headshots_pivot_is_set:
            self.next_prompt_id = "REGISTER_HEADSHOTS_PIVOT"
            REGISTER_HEADSHOTS_PIVOT.next_id = functions.pivots_done_next_page()
        else:
            self.next_prompt_id = next_id
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of kills currently?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}