from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import unlocking_types, settings, setting_states, cosmetics

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_SEE_SETTINGS_MAIN"
        if result.result == "u":
            self.next_prompt_id = "RMU_SEE_SETTINGS_PENDING"
        if result.result == "m":
            # only the settings notifications are marked as read
            functions.mark_changed_unlockings_read(unlocking_types.SETTING)
            self.next_prompt_id = "RMU_SEE_SETTINGS_PENDING"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_settings_table():
    str = ""
    d = localdata.changed_unlockings
    drlen = localdata.CHANGED_UNLOCKINGS_R_LENGTH
    dsize = d.__len__() // drlen

    for i in range(dsize):
        type = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_TYPE]
        if type != unlocking_types.SETTING:
            continue
        slot_id = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_SLOT_ID]
        value_id = d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_VALUE_ID]

        slot_name = settings.data[slot_id*settings.R_LENGTH+settings.C_TITLE]

        value_name = setting_states.data[value_id*setting_states.R_LENGTH+setting_states.C_NAME]
        prev = functions.switch_previous_value(type, slot_id, value_id)
        if prev is not None:
            prev_name = "-" if prev < 0 else setting_states.data[prev*setting_states.R_LENGTH+setting_states.C_NAME]
            str += f"[{slot_name.upper()}]: {prev_name.upper()} -> {value_name.upper()}\n"
        else:
            str += f"[{slot_name.upper()}]: {value_name.upper()}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_settings_table()}"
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