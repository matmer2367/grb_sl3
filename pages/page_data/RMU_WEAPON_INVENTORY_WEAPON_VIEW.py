import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from . import RMU_WEAPON_INVENTORY_WEAPON_RETRIVE

weapon_inventory_index = -1

OPTION_REPAIR = 0
OPTION_CLEAN = 1
OPTION_RETRIEVE = 2
option_list = []
permitted_weapons_id = []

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
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"
            elif option == OPTION_CLEAN and functions.check_score_values_price_buyable_rawstr("CL:80"):
                functions.subtract_from_scores_rawstr("CL:80")
                localdata.weapons_storage[weapon_inventory_index*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] = weapon_states.CLEAN
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"
            elif option == OPTION_RETRIEVE:
                RMU_WEAPON_INVENTORY_WEAPON_RETRIVE.weapon_retrieved_inventory_id = weapon_inventory_index
                self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_RETRIVE"

    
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

def update_permitted_weapons_list():
    global permitted_weapons_id
    permitted_weapons_id.clear()
    weapon_usage_permissions = functions.get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)
    for v in functions.data_iterate_set(weapon_usage_permissions, localdata.UNLOCKINGS_R_LENGTH):
        print(v)
    for i in range(weapon_usage_permissions.__len__() // localdata.UNLOCKINGS_R_LENGTH):
        wp_id = weapon_usage_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID]
        if weapon_usage_permissions[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID] == True:
            permitted_weapons_id.append(wp_id)
        
def get_options_str() -> str:
    global option_list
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
        if get_weapon_id() in permitted_weapons_id:
            str += f"[{count}] RETRIVE - (INGAME BLUEPRINT IS REQUIRED)\n"
            count += 1
            option_list.append(OPTION_RETRIEVE)
        else:
            str += f"[-] RETRIVE - YOU CANNOT RETRIVE DUE TO NOT HAVING PERMISSION TO USE\n"
            count += 1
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