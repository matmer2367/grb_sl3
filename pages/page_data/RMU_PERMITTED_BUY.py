from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import teams, unlocking_types, items, vehicles

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "m":
            # only the buy notification is marked as read, the other notifications stay
            functions.mark_changed_unlockings_read(unlocking_types.ITEM_BUY_PERMISSION)
            self.next_prompt_id = "RMU_PERMITTED_BUY"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_item_buy_permissions() -> str:
    str = ""

    items_unlocked = functions.get_unlockings_filter(unlocking_types.ITEM_BUY_PERMISSION)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    name = ""
    for val in items_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_SLOT_ID:
            name = items.data[val*items.R_LENGTH+items.C_NAME]
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            if val == True:
                str += f"- [{name}]\n"

        rpointer += 1
        if rpointer >= rlen:
            rpointer = 0

    return str

def recieve_vehicle_spawn_permissions() -> str:
    str = ""

    vehicles_unlocked = functions.get_unlockings_filter(unlocking_types.VEHICLE_TO_SPAWN)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    name = ""
    for val in vehicles_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_SLOT_ID:
            name = vehicles.data[val*vehicles.R_LENGTH+vehicles.C_NAME]
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            if val == True:
                str += f"- [{name}]\n"

        rpointer += 1
        if rpointer >= rlen:
            rpointer = 0

    return str

#mandatory
msg = [
    lambda:
        "ITEMS BUY PERMISSIONS:\n"
        "-----------------------------\n"
        f"{recieve_item_buy_permissions()}"
        "-----------------------------\n"
        "VEHICLE TO SPAWN PERMITTED:\n"
        "-----------------------------\n"
        f"{recieve_vehicle_spawn_permissions()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.MARK_AS_READ
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("m")]}