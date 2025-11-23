import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from gamedata.unlockings_data import data
from . import CHANGES_WEAPONS, CHANGES_GENERAL_RULES, SERVICE_BIWAK_REGISTER_KILLS_PIVOT
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            gamedata.shared.load_from_file("./save_data.json")
            if gamedata.shared.kill_amount_pivot_is_set:
                self.next_prompt_id = "RMU_MENUE"
            else:
                self.next_prompt_id = "START_SCREEN_COSMETICS"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass


#mandatory
msg = [
    lambda:
        "Press Continue to Start"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GAME LOADER",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}