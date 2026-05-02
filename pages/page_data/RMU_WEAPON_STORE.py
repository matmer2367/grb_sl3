import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from . import RMU_WEAPON_INVENTORY_WEAPON_VIEW

weapon_store_list = []

class DefInputHandler(InputHandler):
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
        pass
    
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
    str = ""
    count = 0
    for wp_i in weapon_store_list:
        ressource_price = weapons.data[wp_i*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]
        str += f"[{count}] {weapons.data[wp_i*weapons.R_LENGTH+weapons.C_NAME]}".ljust(40)+f"({ressource_price})\n"
        count += 1
    return str

#mandatory
msg = [
    lambda:
        f"{functions.get_score_overview_store_string()}\n"
        f"WEAPONS: (PERMITTED)\n"
        "----------------------------------------------\n"
        f"{get_weapons_store_list()}"
        "----------------------------------------------\n"
        "TYPE IN NUMBER TO SELECT WEAPON:"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}