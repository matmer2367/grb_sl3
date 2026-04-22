from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from gamedata import region

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_spawn_location():
    region_id = localdata.spawn_region
    dscore = region.data
    drlen = region.R_LENGTH
    return dscore[region_id*drlen+region.C_NAME]

#mandatory
msg = [
    lambda:
        f"Spawn region: {recieve_current_spawn_location().upper()}\n"
        "---STEPS--------------------------------------------\n"
        "1. Teleport to Biwak in the region\n"
        "2. Go to inventory and check for any intel grenades and throw them away\n"
        "3. Open Biwak tent\n"
        "4. Sell all items in inventory\n"
        "5. Go to menue and apply all pending changes to be made\n"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}