import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors

next_prompt = ""
old_number = 0
keyword = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        pass

    def handleOptionInput(self, result: UserInputResult):
        global old_number
        old_number = result.result
        self.next_prompt_id = next_prompt
        gamedata.shared.set_old_score(old_number)
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
message = lambda: f"Type in how many {keyword} you have before continuing:"

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "CREDITS COUNTER",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}