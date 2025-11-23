import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors

next_id = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        pass

    def handleOptionInput(self, result: UserInputResult):
        gamedata.shared.set_killcount_pivot(result.result)
        self.next_prompt_id = next_id
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        "WELKOME TO THE BIWAK STATION SERVICE (KILLS PIVOT)\n"
        "------------------------------------------------------\n"
        "What is the number of headshot kills currently?"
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