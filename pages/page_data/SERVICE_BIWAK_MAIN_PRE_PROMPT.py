
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
import timer
from ..bcolors import bcolors
from . import NUMBER_IN_NEW, NUMBER_IN_OLD, SERVICE_BIWAK_REGISTER_KILLS_PIVOT

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            if not gamedata.shared.is_kill_amount_pivot_set():
                self.next_prompt_id = "SERVICE_BIWAK_REGISTER_KILLS_PIVOT"
                SERVICE_BIWAK_REGISTER_KILLS_PIVOT.next_id = "SERVICE_BIWAK_MAIN"
            else:
                self.next_prompt_id = "SERVICE_BIWAK_REGISTER_KILLS_CURRENT"
        if result.result == "n":
            self.next_prompt_id = "RMU_MENUE"
        

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "-----------------------------------------------------\n"
        "WELKOME TO THE BIWAK STATION SERVICE\n"
        "------------------------------------------------------\n"
        "Are you currently on a biwak tent?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}