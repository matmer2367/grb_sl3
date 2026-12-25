import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils.RessourcePrice import RessourcePrice
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_supported_attachements, weapon_types, weapon_upgrade_types, weapons
from . import RMU_WEAPON_INVENTORY_WEAPON_RETRIVE

WEAPONS_ID_LIST_C_WP_ID = 0
WEAPONS_ID_LIST_C_PRICE_STR = 1
WEAPONS_ID_LIST_R_LENGTH = WEAPONS_ID_LIST_C_PRICE_STR+1
weapon_ids_list = []
weapon_to_scramble_id = -1
weapon_to_scramble_inv_index = -1

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"

    def handleOptionInput(self, result: UserInputResult):
        if weapon_ids_list.__len__() // WEAPONS_ID_LIST_R_LENGTH > result.result >= 0:
            wp_id = weapon_ids_list[result.result*WEAPONS_ID_LIST_R_LENGTH+WEAPONS_ID_LIST_C_WP_ID]
            price = weapon_ids_list[result.result*WEAPONS_ID_LIST_R_LENGTH+WEAPONS_ID_LIST_C_PRICE_STR]
            if functions.check_score_values_price_buyable_rawstr(price):
                functions.subtract_from_scores_rawstr(price)
                localdata.weapons_storage[weapon_to_scramble_inv_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID] = wp_id
                if functions.check_score_values_price_buyable_rawstr("CL:80"):
                    functions.subtract_from_scores_rawstr("CL:80")
                    localdata.weapons_storage[weapon_to_scramble_inv_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] = weapon_states.CLEAN
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"
            else:
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_REMOUNT"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_weapons_allowed_usage_list():
    global weapon_ids_list, weapon_to_scramble_id
    str = ""
    
    wp_usage_perm_list = functions.data_filter(localdata.unlockings, localdata.UNLOCKINGS_R_LENGTH, localdata.UNLOCKINGS_C_TYPE, unlocking_types.WEAPON_USAGE_PERMISSION)
    allowed_weapons_list = functions.data_filter(wp_usage_perm_list, localdata.UNLOCKINGS_R_LENGTH, localdata.UNLOCKINGS_C_VALUE_ID, True)
    allowed_weapon_ids = functions.data_select_columns(allowed_weapons_list, localdata.UNLOCKINGS_R_LENGTH, localdata.UNLOCKINGS_C_SLOT_ID)
    wp_id_count = 0
    select_count = 0
    for w in functions.data_iterate_set(weapons.data, weapons.R_LENGTH):
        if wp_id_count in allowed_weapon_ids:
            price = RessourcePrice(w[weapons.C_RESSOURCE_PRICE]) - RessourcePrice(weapons.data[weapon_to_scramble_id*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]) + RessourcePrice("CNTR:250")
            str += f"[{select_count}] ({weapon_types.data[w[weapons.C_WEAPON_TYPE]*weapon_types.R_LENGTH+weapon_types.C_NAME].upper()}): {w[weapons.C_NAME].upper()}:".ljust(30)+f"({price})"+"\n"
            weapon_ids_list.append(wp_id_count)
            weapon_ids_list.append(price.__repr__())
            select_count += 1
        wp_id_count += 1
    return str

#mandatory
msg = [
    lambda:
        f"{functions.get_score_overview_store_string()}\n"
        ".....................\n"
        f"WEAPON TO REMOUNT: [{weapons.data[weapon_to_scramble_id*weapons.R_LENGTH+weapons.C_NAME]}]\n"
        f"SCRAMBLE SURPLUS: [+ {weapons.data[weapon_to_scramble_id*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]}]\n"
        ".....................\n"
        f"{get_weapons_allowed_usage_list()}\n"
        "----------------------------------------------\n"
        f"TYPE NUMBER TO SELECT WEAPON\n"
        "TOTAL PRICE WILL BE BASE PRICE (CNTR:250) + (REMOUNT PRICE) - (WEAPON SCRAMBLE SURPLUS)\n"
        "IF PRICE IS BELOW ZERO, THAT AMOUNT WILL BE ADDED TO YOUR SCORE"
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