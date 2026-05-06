# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
from gamedata import region, teammates
import localdata
from pages.page_data import RMU_OPERATION_CONF_MAIN
# Nice to have
from ..bcolors import bcolors

operation_amounts = -1

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        usr_in = result.result
        if operation_amounts > usr_in >= 0:
            RMU_OPERATION_CONF_MAIN.selected_outpost_id = usr_in
            self.next_prompt_id = "RMU_OPERATION_CONF_MAIN"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_operation_info() -> str:
    global operation_amounts
    str = ""
    count = 0
    for o in functions.data_iterate_set(localdata.registered_outposts, localdata.REGISTERED_OUTPOSTS_R_LENGTH):
        region_id = o[localdata.REGISTERED_OUTPOSTS_C_REGION_ID]
        str += f"[{count}] {region.data[region_id*region.R_LENGTH+region.C_NAME].upper()}:"
        str += f" - [{o[localdata.REGISTERED_OUTPOSTS_C_NAME].upper()}]\n"
        str += f"\tADDITIONAL NOTES: {o[localdata.REGISTERED_OUTPOSTS_C_CONTEXT]}\n"
        count += 1
    operation_amounts = count
    return str


#mandatory
msg = [
    lambda: 
        f"{get_operation_info()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0,99999)]}