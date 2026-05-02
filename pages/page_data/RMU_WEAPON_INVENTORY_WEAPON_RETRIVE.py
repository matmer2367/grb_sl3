import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons

weapon_retrieved_inventory_id = -1

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
        if result.result == "c":
            for i in range(localdata.WEAPONS_STORAGE_R_LENGTH):
                localdata.weapons_storage.pop(weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH)
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_weapon_model_name():
    if weapon_retrieved_inventory_id == -1:
        return ""
    weapon_id = localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
    return weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_NAME]

def get_weapon_type_name():
    if weapon_retrieved_inventory_id == -1:
        return ""
    type_id = weapons.data[weapon_retrieved_inventory_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]
    return weapon_types.data[type_id*weapon_types.R_LENGTH+weapon_types.C_NAME]

def is_weapon_cleaned() -> bool:
    if weapon_retrieved_inventory_id == -1:
        return False
    return localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] == weapon_states.CLEAN

def get_first_instruction() -> str:
    return '1. After buying it, clean it once, since it is marked as clean condition' if is_weapon_cleaned() else '1. Your weapon is still dirty so by the rules you do not clean it ingame'

#mandatory
msg = [
    lambda:
        f"You can retrieve your weapon by purchasing it from the blueprints in the\n"
        f"ingame biwak store. If you dont have the blueprint unlocked, go return (r).\n"
        "----------------------------------------------\n"
        f"Model: {get_weapon_type_name().upper()} [{get_weapon_model_name()}]\n"
        f"{get_first_instruction()}\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}