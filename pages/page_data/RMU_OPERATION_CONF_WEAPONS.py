# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
import localdata
# Nice to have
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OPERATION_CONF_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def weapon_slots_upgraded() -> bool:
    return False

def get_upgradables() -> str:
    str = ""
    if not weapon_slots_upgraded():
        str += f"WEAPON SLOTS: 1\n"
        str += f"\tUPGRADE: [0] - (CNTR:150,CL:35)\n"
    else:
        str += f"WEAPON SLOTS: 2\n"
    return str

#mandatory
msg = [
    lambda: 
        "WEAPONS:\n"
        "........................\n"
        "[b]: BUY WEAPONS\n"
        "[i]: IMPORT FROM CONFISCATED INVENTORY\n"
        "........................\n"
        f"{get_upgradables()}"
        "........................\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}