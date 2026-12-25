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
        if result.result == "t":
            functions.reroll_teammate_weapon(RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id)
            self.next_prompt_id = "RMU_NEW_TEAMMATE_NOTIFY_INFO"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_intro() -> str:
    if localdata.squad_phase:
        return (f"[{get_teammate_name().upper()}] JOINS YOUR SQUAD AS PERMANENT PARTNER.\n"
                "He stays with you until your squad is wiped out.\n")
    return ""

def get_weapon_name() -> str:
    wid = functions.get_teammate_setup(RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id)[0]
    if wid == -1:
        return "NONE ALLOWED (HE GOES WITHOUT A PRIMARY WEAPON)"
    return weapons.data[wid*weapons.R_LENGTH+weapons.C_NAME].upper()

def get_color_step() -> str:
    if localdata.squad_phase:
        return "Set his [TOP COLOR] to match your squad (any color, same as the rest of the team)"
    color = cosmetic_color.data[functions.get_teammate_setup(RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id)[1]*cosmetic_color.R_LENGTH+cosmetic_color.C_NAME]
    return f"change his [TOP COLOR] to {color}"

def get_attachment_text() -> str:
    wid = functions.get_teammate_setup(RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id)[0]
    return "".join(f"- {l}\n" for l in functions.get_weapon_attachment_lines(wid))

def get_teammate_name():
    return teammates.data[RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id*teammates.R_LENGTH+teammates.C_NAME]

#mandatory
msg = [
    lambda:
        f"{get_intro()}"
        "STEPS:\n"
        f"1. Activate Teammate [{get_teammate_name().upper()}] in the lobby\n"
        "2. Copy your apperance to his\n"
        f"3. {get_color_step()}\n"
        f"4. Give him the weapon [{get_weapon_name()}] and change the attachments to:\n"
        f"{get_attachment_text()}"
        "......\n"
        "Can't get this weapon (no blueprint and not buyable in the shop)?\n"
        "Check that in the game yourself and press [t] to roll another weapon.",
        
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.ROTATE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}