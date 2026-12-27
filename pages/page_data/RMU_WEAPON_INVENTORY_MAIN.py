import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from utils import weapon_list
from . import RMU_WEAPON_INVENTORY_WEAPON_VIEW, RMU_WEAPON_STORE

current_search_text = ""

class DefInputHandler(InputHandler):
    takes_empty_input = True   # empty Enter clears the search
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "s":
            RMU_WEAPON_STORE.update_weapon_store_list()
            self.next_prompt_id = "RMU_WEAPON_STORE"

    def handleOptionInput(self, result: UserInputResult):
        wp_st_size = localdata.weapons_storage.__len__() // localdata.WEAPONS_STORAGE_R_LENGTH
        if wp_st_size > result.result >= 0:
            RMU_WEAPON_INVENTORY_WEAPON_VIEW.weapon_inventory_index = result.result
            RMU_WEAPON_INVENTORY_WEAPON_VIEW.update_permitted_weapons_buy_list()
            RMU_WEAPON_INVENTORY_WEAPON_VIEW.update_permitted_weapons_usage_list()
            RMU_WEAPON_INVENTORY_WEAPON_VIEW.update_max_upgrade_lvls()
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def on_next_prompt_id_changed(self):
        pass

def get_permitted_usage_ids() -> set:
    # rows of the unlockings table are localdata.UNLOCKINGS_R_LENGTH wide (type, slot, value, order)
    permissions = functions.get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)
    return {
        permissions[i+localdata.UNLOCKINGS_C_SLOT_ID]
        for i in functions.data_iterate_index(permissions, localdata.UNLOCKINGS_R_LENGTH)
        if permissions[i+localdata.UNLOCKINGS_C_VALUE_ID]
    }

def get_weapons_str() -> str:
    str_out = ""
    permitted_ids = get_permitted_usage_ids()
    drlen = localdata.WEAPONS_STORAGE_R_LENGTH
    for i in range(localdata.weapons_storage.__len__() // drlen):
        # i is the real storage index, the selection in handleOptionInput relies on it
        wp_id = localdata.weapons_storage[i*drlen+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
        if not weapon_list.matches_search(wp_id, current_search_text):
            continue
        name = weapon_list.get_name(wp_id)
        type_name = weapon_list.get_type_name(wp_id)
        state_id = localdata.weapons_storage[i*drlen+localdata.WEAPONS_STORAGE_C_WEAPON_STATE]
        state_name = weapon_states.data[state_id*weapon_states.R_LENGTH+weapon_states.C_NAME].upper()
        lvls = (
            f"{localdata.weapons_storage[i*drlen+localdata.WEAPONS_STORAGE_C_ASSAULT_LVL]},"
            f"{localdata.weapons_storage[i*drlen+localdata.WEAPONS_STORAGE_C_ACCURACY_LVL]},"
            f"{localdata.weapons_storage[i*drlen+localdata.WEAPONS_STORAGE_C_STEALTH_LVL]}"
        )
        line = f"[{i:>2}] {type_name:<4} {name:<24} {state_name:<6} {lvls}"
        if wp_id in permitted_ids:
            line = f"{bcolors.GREEN}{line}{bcolors.ENDC}"
        str_out += line + "\n"
    if str_out == "":
        str_out = "NO WEAPON MATCHES THE SEARCH\n"
    return str_out

#mandatory
msg = [
    lambda:
        f"WEAPONS: TYPE  NAME                     STATE  LVL[A,ACC,STE]\n"
        f"{bcolors.GREEN}GREEN{bcolors.ENDC} = PERMITTED TO USE\n"
        "----------------------------------------------\n"
        f"{get_weapons_str()}"
        "----------------------------------------------\n"
        "[s]: TO OPEN WEAPON STORE\n"
        "TYPE TEXT TO SEARCH WEAPON (NAME OR TYPE):\n"
        f"{weapon_list.search_field_str(current_search_text)}\n"
        "(EMPTY TEXT CLEARS THE SEARCH)\n"
        "TYPE IN NUMBER TO SELECT WEAPON:"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("s"), userInput.StringCondition()]}
