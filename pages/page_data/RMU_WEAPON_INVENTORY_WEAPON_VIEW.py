import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import RMU_WEAPON_INVENTORY_REMOUNT
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_supported_attachements, weapon_types, weapon_upgrade_types, weapons
from . import RMU_WEAPON_INVENTORY_WEAPON_RETRIVE

weapon_inventory_index = -1

OPTION_REPAIR = 0
OPTION_CLEAN = 1
OPTION_RETRIEVE = 2
OPTION_UPGRADE_ASSAULT = 3
OPTION_UPGRADE_ACCURACY = 4
OPTION_UPGRADE_STEALTH = 5
OPTION_REMOUNT = 6
option_list = []
permitted_buy_weapons_id = []
permitted_usage_weapons_id = []

max_upgrade_assault = 0
max_upgrade_accuracy = 0
max_upgrade_stealth = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "r":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        if option_list.__len__() > result.result >= 0:
            option = option_list[result.result]
            if option == OPTION_REPAIR and functions.check_score_values_price_buyable_rawstr("CNTR:40,CL:20"):
                functions.subtract_from_scores_rawstr("CNTR:40,CL:20")
                next_state = weapon_states.CLEAN if random.random() > 0.5 else weapon_states.DIRTY
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] = next_state
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
            elif option == OPTION_CLEAN and functions.check_score_values_price_buyable_rawstr("CL:80"):
                functions.subtract_from_scores_rawstr("CL:80")
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] = weapon_states.CLEAN
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
            elif option == OPTION_RETRIEVE:
                RMU_WEAPON_INVENTORY_WEAPON_RETRIVE.weapon_retrieved_inventory_id = weapon_inventory_index
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_RETRIVE"
            elif option == OPTION_UPGRADE_ASSAULT and functions.check_score_values_price_buyable_rawstr("CNTR:650"):
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_ASSAULT_LVL] += 1
                functions.subtract_from_scores_rawstr("CNTR:650")
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
            elif option == OPTION_UPGRADE_ACCURACY and functions.check_score_values_price_buyable_rawstr("CNTR:750"):
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_ACCURACY_LVL] += 1
                functions.subtract_from_scores_rawstr("CNTR:750")
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
            elif option == OPTION_UPGRADE_STEALTH and functions.check_score_values_price_buyable_rawstr("CNTR:800"):
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_STEALTH_LVL] += 1
                functions.subtract_from_scores_rawstr("CNTR:800")
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
            elif option == OPTION_REMOUNT and functions.check_score_values_price_buyable_rawstr("TCH:2500,CNTR:250"):
                RMU_WEAPON_INVENTORY_REMOUNT.weapon_to_scramble_id = localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
                RMU_WEAPON_INVENTORY_REMOUNT.weapon_to_scramble_inv_index = weapon_inventory_index
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_REMOUNT"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_weapon_name() -> str:
    if weapon_inventory_index == -1:
        return ""
    wp_id = localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
    return weapons.data[wp_id*weapons.R_LENGTH+weapons.C_NAME]

def get_weapon_col(column: int) -> int:
    if weapon_inventory_index == -1:
        return ""
    return localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+column]

def get_weapon_id() -> int:
    if weapon_inventory_index == -1:
        return -1
    return localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]

def update_max_upgrade_lvls():
    global max_upgrade_assault, max_upgrade_accuracy, max_upgrade_stealth
    weapon_attachements_upgrades = functions.data_filter(
        weapon_supported_attachements.data,
        weapon_supported_attachements.R_LENGTH,
        weapon_supported_attachements.C_WEAPON_ID,
        get_weapon_id()
    )
    
    group_by_upgrade_type = functions.data_group_by_max(
        weapon_attachements_upgrades,
        weapon_supported_attachements.R_LENGTH,
        weapon_supported_attachements.C_UPGRADE_TYPE,
        weapon_supported_attachements.C_UPGRADE_LVL_TO_REACH
    )

    for v in functions.data_iterate_set(group_by_upgrade_type, 2):
        upgrade_type_id = v[0]
        upgrade_lvl_max = v[1]
        if upgrade_type_id == weapon_upgrade_types.ASSAULT:
            max_upgrade_assault = upgrade_lvl_max
        if upgrade_type_id == weapon_upgrade_types.ACCURACY:
            max_upgrade_accuracy = upgrade_lvl_max
        if upgrade_type_id == weapon_upgrade_types.STEALTH:
            max_upgrade_stealth = upgrade_lvl_max

def update_permitted_weapons_buy_list():
    global permitted_buy_weapons_id
    permitted_buy_weapons_id.clear()
    weapon_buy_permissions = functions.get_unlockings_filter(unlocking_types.WEAPON_BUY_PERMISSION)
    for i in range(weapon_buy_permissions.__len__() // localdata.UNLOCKINGS_R_LENGTH):
        wp_id = weapon_buy_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID]
        if weapon_buy_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID] == True:
            permitted_buy_weapons_id.append(wp_id)

def update_permitted_weapons_usage_list():
    global permitted_usage_weapons_id
    permitted_usage_weapons_id.clear()
    weapon_use_permissions = functions.get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)
    for i in range(weapon_use_permissions.__len__() // localdata.UNLOCKINGS_R_LENGTH):
        wp_id = weapon_use_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID]
        if weapon_use_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID] == True:
            permitted_usage_weapons_id.append(wp_id)

def get_options_str() -> str:
    global option_list, permitted_buy_weapons_id
    option_list.clear()
    str = ""
    count = 0
    if weapon_inventory_index == -1:
        return ""
    if get_weapon_col(localdata.WEAPONS_STORAGE_C_WEAPON_STATE) == weapon_states.BROKEN:
        str += f"[{count}] REPAIR - (CNTR:40,CL:20)\n"
        option_list.append(OPTION_REPAIR)
        count += 1
    else:
        if get_weapon_col(localdata.WEAPONS_STORAGE_C_WEAPON_STATE) == weapon_states.DIRTY:
            str += f"[{count}] CLEAN UP - (CL:80)\n"
            option_list.append(OPTION_CLEAN)
            count += 1
        
        if get_weapon_col(localdata.WEAPONS_STORAGE_C_ASSAULT_LVL) < max_upgrade_assault:
            str += f"[{count}] UPGRADE ASSAULT - (CNTR:650)\n"
            option_list.append(OPTION_UPGRADE_ASSAULT)
            count += 1

        if get_weapon_col(localdata.WEAPONS_STORAGE_C_ACCURACY_LVL) < max_upgrade_accuracy:
            str += f"[{count}] UPGRADE ACCURACY - (CNTR:750)\n"
            option_list.append(OPTION_UPGRADE_ACCURACY)
            count += 1

        if get_weapon_col(localdata.WEAPONS_STORAGE_C_STEALTH_LVL) < max_upgrade_stealth:
            str += f"[{count}] UPGRADE STEALTH - (CNTR:800)\n"
            option_list.append(OPTION_UPGRADE_STEALTH)
            count += 1
        
        if functions.check_score_values_price_buyable_rawstr("TCH:2500,CNTR:250"):
            str += f"[{count}] REMOUNT - BASE PRICE: (CNTR:250)\n"
            option_list.append(OPTION_REMOUNT)
            count += 1

        if get_weapon_id() not in permitted_usage_weapons_id:
            str += f"[-] RETRIEVE - YOU CANNOT RETRIEVE DUE TO NOT HAVING PERMISSION TO USE\n"
            count += 1
        else:
            str += f"[{count}] RETRIEVE - (INGAME BLUEPRINT IS REQUIRED)\n"
            count += 1
            option_list.append(OPTION_RETRIEVE)
    return str

#mandatory
msg = [
    lambda:
        f"{functions.get_score_overview_store_string()}\n"
        f"WEAPON: {get_weapon_name()}: [{get_weapon_col(localdata.WEAPONS_STORAGE_C_ASSAULT_LVL)}, {get_weapon_col(localdata.WEAPONS_STORAGE_C_ACCURACY_LVL)}, {get_weapon_col(localdata.WEAPONS_STORAGE_C_STEALTH_LVL)}]\n"
        "----------------------------------------------\n"
        f"{get_options_str()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}