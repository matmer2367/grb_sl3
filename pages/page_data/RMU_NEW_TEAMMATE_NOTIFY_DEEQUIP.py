from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import RMU_NEW_TEAMMATE_NOTIFY
from ..bcolors import bcolors
import localdata, functions
from gamedata import base_types, cosmetic_color, teammates, weapons

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = functions.next_page_after_round("RMU_MENUE")

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_teammate_name():
    return teammates.data[RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id*teammates.R_LENGTH+teammates.C_NAME]

#mandatory
msg = [
    lambda:
        "BEFORE CONTINUING:\n"
        f"Your teammate [{get_teammate_name().upper()}] is no longer available due to his end of duty.\n"
        f"1. Deselect all Teamembers in the lobby menue before continuing\n"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}