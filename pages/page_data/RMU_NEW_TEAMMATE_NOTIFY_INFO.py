from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import RMU_NEW_TEAMMATE_NOTIFY
from ..bcolors import bcolors
import localdata, functions
from gamedata import base_types, cosmetic_color, teammates, weapons

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "RMU_MENUE"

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
        "STEPS:\n"
        f"1. Activate Teammate [{get_teammate_name().upper()}] in the lobby\n"
        "2. Copy your apperance to his\n"
        f"3. change his [TOP COLOR] to {cosmetic_color.data[functions.get_new_teammate_random__top_color_id()*cosmetic_color.R_LENGTH+cosmetic_color.C_NAME]}\n"
        f"4. Give him the weapon [{weapons.data[functions.get_new_teammate_random_weapon_id()*weapons.R_LENGTH+weapons.C_NAME].upper()}] and change the attachments to:\n"
        "- [MUZZLE]: STANDARD MUZZLE\n"
        "- [RAILS]: RAIL COVER\n"
        "- [SCOPES]: BUILT-IN IRONSIGHT / FOLDING IRONSIGHT\n"
        "\t(If using DMR or Sniper without having these optics selectable, use SLX5)\n"
        "- [UNDERBARRELS]: UNDERBARREL RAIL\n"
        "- [MAGAZINES]: STANDARD MAGAZINE\n",
        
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