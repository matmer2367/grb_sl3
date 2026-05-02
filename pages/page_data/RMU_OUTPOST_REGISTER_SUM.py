# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
import localdata
# Nice to have
from ..bcolors import bcolors
from gamedata import region

from . import RMU_OUTPOST_REGISTER_1, RMU_OUTPOST_REGISTER_2, RMU_OUTPOST_REGISTER_3

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OUTPOST_REGISTER_3"
        if result.result == "c":
            localdata.registered_outposts.append(RMU_OUTPOST_REGISTER_1.registered_region)
            localdata.registered_outposts.append(RMU_OUTPOST_REGISTER_2.registered_outpost_name)
            localdata.registered_outposts.append(RMU_OUTPOST_REGISTER_3.registered_additional_notes)
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_outpost_name() -> str:
    o_id = RMU_OUTPOST_REGISTER_1.registered_region
    return region.data[o_id*region.R_LENGTH+region.C_NAME]

#mandatory
msg = [
    lambda: 
        "ENTERED OUTPOST INFO:\n"
        f"REGION: [{get_outpost_name().upper()}]\n"
        f"NAME: {RMU_OUTPOST_REGISTER_2.registered_outpost_name.upper()}\n"
        "......................................................................\n"
        f"ADDITIONAL NOTES: {RMU_OUTPOST_REGISTER_3.registered_additional_notes}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}