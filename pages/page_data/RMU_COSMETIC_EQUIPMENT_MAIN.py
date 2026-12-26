from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from ..bcolors import bcolors
import localdata
from gamedata import unlocking_types, cosmetic_slots, cosmetic_types, cosmetics, weapon_types, weapons, classes, weapon_attachements, vehicles

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "u":
            self.next_prompt_id = "RMU_COSMETIC_EQUIPMENT_PENDING"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_cosmetics_table():
    str = ""
    d = localdata.unlockings
    drlen = localdata.UNLOCKINGS_R_LENGTH
    dsize = d.__len__() // drlen

    for i in range(dsize):
        type = d[i*drlen+localdata.UNLOCKINGS_C_TYPE]
        if type not in (unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PERMA, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK):
            continue
        slot_id = d[i*drlen+localdata.UNLOCKINGS_C_SLOT_ID]
        value_id = d[i*drlen+localdata.UNLOCKINGS_C_VALUE_ID]
        slot_name = cosmetic_slots.data[slot_id*cosmetic_slots.R_LENGTH+cosmetic_slots.C_NAME]
        #cosmetic_type_id = cosmetic_slots.data[slot_id*cosmetic_slots.R_LENGTH+cosmetic_slots.C_COSMETIC_TYPE]
        #cosmetic_type_name = cosmetic_types.data[cosmetic_type_id*cosmetic_types.R_LENGTH+cosmetic_types.C_NAME]
        value_name = cosmetics.data[value_id*cosmetics.R_LENGTH+cosmetics.C_NAME]
        str += f"[{slot_name.upper()}]: {value_name.upper()}\n"
    return str

def recieve_weapon_usage_permissions() -> str:
    str = ""

    weapons_unlocked = functions.get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    name = ""
    for val in weapons_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_SLOT_ID:
            wp_type_name = weapon_types.data[weapons.data[val*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]*weapon_types.R_LENGTH+weapon_types.C_NAME]
            name = weapons.data[val*weapons.R_LENGTH+weapons.C_NAME]
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            if val == True:
                str += f"- [{wp_type_name.upper()}]: {name.upper()}\n"

        rpointer += 1
        if rpointer >= rlen:
            rpointer = 0

    return str

def recieve_attachement_usage_permissions() -> str:
    str = ""

    attachements_unlocked = functions.get_unlockings_filter(unlocking_types.WEAPON_ATTACHEMENT_PERSMISSON)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    name = ""
    for val in attachements_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_SLOT_ID:
            name = weapon_attachements.data[val*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME]
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            if val == True:
                str += f"- [{name}]\n"

        rpointer += 1
        if rpointer >= rlen:
            rpointer = 0

    return str

def get_current_class() -> str:
    class_to_use = functions.get_unlockings_filter(unlocking_types.CLASS_TO_USE)
    if class_to_use.__len__() == 0:
        return ""
    else:
        return classes.data[class_to_use[localdata.UNLOCKINGS_C_VALUE_ID]*classes.R_LENGTH+classes.C_NAME]

def loadout_block() -> str:
    '''The weapons and attachements the player has registered as currently used.'''
    from . import RMU_LOADOUT
    return f"WEAPONS IN USE:\n-----------------------------\n{RMU_LOADOUT.loadout_text()}"

#mandatory
msg = [
    lambda:
        "CLASS TO USE:\n"
        "-----------------------------\n"
        f"[{get_current_class().upper()}]\n"
        "-----------------------------\n"
        "COSMETICS:\n"
        "-----------------------------\n"
        f"{recieve_current_cosmetics_table()}"
        "-----------------------------\n"
        "WEAPON USAGE PERMISSIONS:\n"
        "-----------------------------\n"
        f"{recieve_weapon_usage_permissions()}"
        "-----------------------------\n"
        f"{loadout_block()}"
        "-----------------------------\n"
        #"-----------------------------\n"
        #"ATTACHEMENT USAGE PERMISSIONS:\n"
        #"-----------------------------\n"
        #f"{recieve_attachement_usage_permissions()}"
        ".....\n"
        "PRESS U TO COMPARE WITH THE PREVIOUS SETUP"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.UPDATE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}