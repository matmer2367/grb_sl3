from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import base_types, teammates

next_teammate_id = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            localdata.current_teammates.append(next_teammate_id)
            functions.roll_teammate_setup(next_teammate_id)
            functions.unblock_unlockings()
            functions.save_localdata_to_file()
            self.next_prompt_id = "RMU_NEW_TEAMMATE_NOTIFY_INFO"
        if result.result == "n":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_teammate_name():
    return teammates.data[next_teammate_id*teammates.R_LENGTH+teammates.C_NAME]

#mandatory
msg = [
    lambda:
        f"[{get_teammate_name().upper()}] wants to join the brawl!\n"
        "......\n"
        "WOULD YOU LIKE HIM TO JOIN?"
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