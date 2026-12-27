import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from utils import weapon_list
from . import RMU_WEAPON_INVENTORY_WEAPON_VIEW

weapon_store_list = []
current_search_text = ""

class DefInputHandler(InputHandler):
    takes_empty_input = True   # empty Enter clears the search
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        if weapon_store_list.__len__() > result.result >= 0:
            usr_in = result.result
            weapon_id = weapon_store_list[usr_in]
            weapon_price = weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]
            if not functions.check_score_values_price_buyable_rawstr(weapon_price):
                return
            functions.subtract_from_scores_rawstr(weapon_price)
            localdata.weapons_storage.append(weapon_id)
            localdata.weapons_storage.append(weapon_states.CLEAN)
            localdata.weapons_storage.append(0)
            localdata.weapons_storage.append(0)
            localdata.weapons_storage.append(0)
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_WEAPON_STORE"

    def on_next_prompt_id_changed(self):
        pass

def update_weapon_store_list():
    global weapon_store_list
    weapon_store_list.clear()
    weapon_buy_permissions = functions.get_unlockings_filter(unlocking_types.WEAPON_BUY_PERMISSION)
    for i in range(weapon_buy_permissions.__len__()//localdata.UNLOCKINGS_R_LENGTH):
        if not weapon_buy_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID]:
            continue
        weapon_id = weapon_buy_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID]
        weapon_store_list.append(weapon_id)

def get_weapons_store_list() -> str:
    str_out = ""
    for i, wp_i in enumerate(weapon_store_list):
        # i is the real list index, the selection in handleOptionInput relies on it
        if not weapon_list.matches_search(wp_i, current_search_text):
            continue
        ressource_price = weapons.data[wp_i*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]
        str_out += f"[{i:>2}] {weapon_list.get_type_name(wp_i):<4} {weapon_list.get_name(wp_i):<24} ({ressource_price})\n"
    if str_out == "":
        str_out = "NO WEAPON MATCHES THE SEARCH\n"
    return str_out

#mandatory
msg = [
    lambda:
        f"{functions.get_score_overview_store_string()}\n"
        f"WEAPONS: (PERMITTED)  TYPE  NAME                     PRICE\n"
        "----------------------------------------------\n"
        f"{get_weapons_store_list()}"
        "----------------------------------------------\n"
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
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.StringCondition()]}
