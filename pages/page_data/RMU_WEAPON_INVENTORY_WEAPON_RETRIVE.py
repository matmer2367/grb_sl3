import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_attachement_types, weapon_attachements, weapon_states, weapon_supported_attachements, weapon_types, weapon_upgrade_types, weapons

weapon_retrieved_inventory_id = -1

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_WEAPON_VIEW"
        if result.result == "c":
            from . import RMU_LOADOUT_REGISTER
            RMU_LOADOUT_REGISTER.prepare(get_weapon_id(), functions.get_weapon_attachment_ids(get_weapon_id(), *get_upgrade_levels()))
            for i in range(localdata.WEAPONS_STORAGE_R_LENGTH):
                localdata.weapons_storage.pop(weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH)
            self.next_prompt_id = "RMU_LOADOUT_REGISTER"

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
    wp_id = localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
    type_id = weapons.data[wp_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]
    return weapon_types.data[type_id*weapon_types.R_LENGTH+weapon_types.C_NAME]

def is_weapon_cleaned() -> bool:
    if weapon_retrieved_inventory_id == -1:
        return False
    return localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_STATE] == weapon_states.CLEAN

def get_first_instruction() -> str:
    return '1. After buying it, clean it once, since it is marked as clean condition' if is_weapon_cleaned() else '1. Your weapon is still dirty so by the rules you do not clean it ingame'

def get_weapon_id() -> int:
    if weapon_retrieved_inventory_id == -1:
        return -1
    return localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]

def get_upgrade_levels() -> tuple:
    base = weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH
    return (localdata.weapons_storage[base+localdata.WEAPONS_STORAGE_C_ASSAULT_LVL],
            localdata.weapons_storage[base+localdata.WEAPONS_STORAGE_C_ACCURACY_LVL],
            localdata.weapons_storage[base+localdata.WEAPONS_STORAGE_C_STEALTH_LVL])

def get_attachements_setup_instruction() -> str:
    str = ""
    wt_id = get_weapon_id()
    if wt_id == -1:
        return
    assault_lvl = localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_ASSAULT_LVL]
    accuracy_lvl = localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_ACCURACY_LVL]
    stealth_lvl = localdata.weapons_storage[weapon_retrieved_inventory_id*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_STEALTH_LVL]

    str += "----------------------------------------------\n"
    str += "2. You have to set up these attachements to your weapon:\n"
    for line in functions.get_weapon_attachment_lines(wt_id, assault_lvl, accuracy_lvl, stealth_lvl):
        str += f"- {line}\n"
    if functions.data_filter(weapon_supported_attachements.data, weapon_supported_attachements.R_LENGTH, weapon_supported_attachements.C_WEAPON_ID, wt_id).__len__() == 0:
        str += "\t(If using DMR or Sniper without having these optics selectable, use SLX5)\n"
        return str
    str += "----------------------------------------------\n"
    str += "3. You are not allowed to remove or change these attachements while your weapon is in you inventory\n"
    str += "4. If you want to modify it, you either confiscate it or buy a new one in the shop\n"
    str += "5. You are allowed to dismantle the weapon if you decide to do it\n"

    return str

#mandatory
msg = [
    lambda:
        f"You can retrieve your weapon by purchasing it from the blueprints in the\n"
        f"ingame biwak store. If you dont have the blueprint unlocked, go return (r).\n"
        "----------------------------------------------\n"
        f"Model: {get_weapon_type_name().upper()} [{get_weapon_model_name()}]\n"
        f"{get_first_instruction()}\n"
        f"{get_attachements_setup_instruction()}"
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