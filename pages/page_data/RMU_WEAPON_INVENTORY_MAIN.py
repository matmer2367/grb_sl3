import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from . import RMU_WEAPON_INVENTORY_WEAPON_VIEW, RMU_WEAPON_STORE

class DefInputHandler(InputHandler):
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
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_weapons_str():
    str = ""
    count = 0
    for w in functions.data_iterate_set(localdata.weapons_storage, localdata.WEAPONS_STORAGE_R_LENGTH):
        weapon_type_name = weapons.data[w[localdata.WEAPONS_STORAGE_C_WEAPON_ID]*weapons.R_LENGTH+weapons.C_NAME]
        state_str = weapon_states.data[w[localdata.WEAPONS_STORAGE_C_WEAPON_STATE]*weapon_states.R_LENGTH+weapon_states.C_NAME]
        str += f"[{count}] ({weapon_type_name.upper()}): [{state_str.upper()}]: [{w[localdata.WEAPONS_STORAGE_C_ASSAULT_LVL]},{w[localdata.WEAPONS_STORAGE_C_ACCURACY_LVL]},{w[localdata.WEAPONS_STORAGE_C_STEALTH_LVL]}]\n"
        count += 1
    return str

#mandatory
msg = [
    lambda:
        f"WEAPONS: LVL:[ASSAULT, ACCURACY, STEALTH]\n"
        "----------------------------------------------\n"
        f"{get_weapons_str()}"
        "----------------------------------------------\n"
        "[s]: TO OPEN WEAPON STORE\n"
        "TYPE IN NUMBER TO SELECT WEAPON:"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("s")]}