import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata
from ..bcolors import bcolors
from . import REGISTER_CQC_PIVOT

next_id = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "REGISTER_KILLS_PIVOT"

    def handleOptionInput(self, result: UserInputResult):
        localdata.headshots_pivot = result.result
        localdata.headshots_current = result.result
        localdata.headshots_pivot_is_set = True
        if not localdata.cqc_pivot_is_set:
            REGISTER_CQC_PIVOT.next_id = next_id
            self.next_prompt_id = "REGISTER_CQC_PIVOT"
        else:
            self.next_prompt_id = next_id
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of headshot kills currently?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999), userInput.CharCondition("r")]}