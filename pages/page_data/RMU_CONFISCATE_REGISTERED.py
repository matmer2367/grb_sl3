import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import weapon_states
from utils import weapon_list
from . import RMU_LOADOUT, RMU_CONFISCATION_RESULT

# Confiscate a currently registered weapon directly into the weapon inventory.
# The upgrade levels are derived from the attachements registered in the slot.

def registered_slots() -> list:
    return [i for i, n in enumerate(RMU_LOADOUT.SLOTS) if localdata.loadout.get(n)]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_CONFISCATION_OVERVIEW"

    def handleOptionInput(self, result: UserInputResult):
        n = result.result
        if n not in registered_slots():
            return
        wp_id, atts = localdata.loadout.pop(RMU_LOADOUT.SLOTS[n])
        a, ac, s = functions.get_weapon_levels_from_attachements(wp_id, atts)
        code, pts = functions.credit_confiscation_points(wp_id)
        RMU_CONFISCATION_RESULT.confiscated = [(weapon_list.get_name(wp_id), 1, code, pts)]
        localdata.weapons_storage.extend([wp_id, weapon_states.BROKEN if random.random() >= 0.7 else weapon_states.DIRTY, a, ac, s])
        self.next_prompt_id = "RMU_CONFISCATION_RESULT"

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def slot_lines() -> str:
    s = ""
    for i in registered_slots():
        wp_id, atts = localdata.loadout[RMU_LOADOUT.SLOTS[i]]
        a, ac, st = functions.get_weapon_levels_from_attachements(wp_id, atts)
        s += f"[{i}] {RMU_LOADOUT.SLOTS[i]}: {weapon_list.get_name(wp_id).upper()} (ASSAULT {a} / ACCURACY {ac} / STEALTH {st})\n"
    return s if s else "NO WEAPON REGISTERED\n"

#mandatory
msg = [
    lambda:
        "CONFISCATE A CARRIED WEAPON\n"
        "-----------------------------\n"
        "WHICH SLOT DO YOU DE-EQUIP? THE WEAPON GOES INTO THE WEAPON INVENTORY,\n"
        "ITS UPGRADE LEVELS ARE TAKEN FROM THE REGISTERED ATTACHEMENTS\n"
        "-----------------------------\n"
        f"{slot_lines()}"
        "-----------------------------\n"
        "TYPE IN NUMBER OF THE SLOT\n"
        "[q]: BACK"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("q")]}
