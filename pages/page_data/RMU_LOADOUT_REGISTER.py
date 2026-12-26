from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import weapon_attachements
from utils import weapon_list
from . import RMU_LOADOUT

# Shown after a weapon was retrieved from the weapon inventory: asks whether it should be registered in a slot.

weapon_id = -1
attachements = []

def prepare(wp_id: int, att_ids: list):
    global weapon_id, attachements
    weapon_id, attachements = wp_id, list(att_ids)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "n":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        n = result.result
        if 0 <= n < len(RMU_LOADOUT.SLOTS) and RMU_LOADOUT.slot_open(n):
            localdata.loadout[RMU_LOADOUT.SLOTS[n]] = [weapon_id, list(attachements)]
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def slot_lines() -> str:
    s = ""
    for i, name in enumerate(RMU_LOADOUT.SLOTS):
        if not RMU_LOADOUT.slot_open(i):
            s += f"[-] {name}: LOCKED (NEEDS A BACKPACK)\n"
            continue
        e = localdata.loadout.get(name)
        s += f"[{i}] {name}: {weapon_list.get_name(e[0]).upper() if e else '-'}\n"
    return s

#mandatory
msg = [
    lambda:
        "REGISTER THE WEAPON?\n"
        "-----------------------------\n"
        f"YOU JUST RETRIEVED: {weapon_list.get_name(weapon_id).upper()}\n"
        "IN WHICH SLOT DO YOU CARRY IT? (A TAKEN SLOT GETS REPLACED)\n"
        "-----------------------------\n"
        f"{slot_lines()}"
        "-----------------------------\n"
        "TYPE IN NUMBER TO REGISTER IT IN THAT SLOT\n"
        "[n]: DO NOT REGISTER"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.NO,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("n")]}
