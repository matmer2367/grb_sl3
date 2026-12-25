from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import unlocking_types, cosmetic_slots, cosmetic_types, cosmetics

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "r":
            self.next_prompt_id = "RMU_COSMETIC_EQUIPMENT_MAIN"
        if result.result == "m":
            # only the cosmetic notifications are marked as read
            functions.mark_changed_unlockings_read(unlocking_types.COSMETIC)
            functions.mark_changed_unlockings_read(unlocking_types.COSMETIC_RANDOM_PER_UNLOCK)
            functions.mark_changed_unlockings_read(unlocking_types.COSMETIC_RANDOM_PERMA)
            self.next_prompt_id = "RMU_COSMETIC_EQUIPMENT_PENDING"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_cosmetics_pending_table():
    str = ""
    d = localdata.changed_unlockings
    drlen = localdata.CHANGED_UNLOCKINGS_R_LENGTH
    dsize = d.__len__() // drlen

    for i in range(dsize):
        type = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_TYPE]
        if type not in (unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PERMA, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK):
            continue
        slot_id = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_SLOT_ID]
        value_id = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_VALUE_ID]
        slot_name = cosmetic_slots.data[slot_id*cosmetic_slots.R_LENGTH+cosmetic_slots.C_NAME]
        value_name = cosmetics.data[value_id*cosmetics.R_LENGTH+cosmetics.C_NAME]
        prev = functions.switch_previous_value(type, slot_id, value_id)
        if prev is not None:
            prev_name = "-" if prev < 0 else cosmetics.data[prev*cosmetics.R_LENGTH+cosmetics.C_NAME]
            str += f"[{slot_name.upper()}]: {prev_name.upper()} -> {value_name.upper()}\n"
        else:
            str += f"[{slot_name.upper()}]: {value_name.upper()}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_cosmetics_pending_table()}"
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
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}