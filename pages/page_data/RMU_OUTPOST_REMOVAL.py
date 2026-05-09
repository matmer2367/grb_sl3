# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
import localdata
# Nice to have
from ..bcolors import bcolors
from gamedata import region


class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OUTPOST_OVERVIEW"

    def handleOptionInput(self, result: UserInputResult):
        usr_in = result.result
        if localdata.registered_outposts.__len__()//localdata.REGISTERED_OUTPOSTS_R_LENGTH > usr_in >= 0:
            for i in range(localdata.REGISTERED_OUTPOSTS_R_LENGTH):
                localdata.registered_outposts.pop(usr_in)
            self.next_prompt_id = "RMU_OUTPOST_OVERVIEW"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_outposts_list():
    str = ""
    count = 0
    for r in functions.data_iterate_set(localdata.registered_outposts, localdata.REGISTERED_OUTPOSTS_R_LENGTH):
        region_name = region.data[r[localdata.REGISTERED_OUTPOSTS_C_REGION_ID]*region.R_LENGTH+region.C_NAME]
        str += f"[{count}] - [{region_name.upper()}] {r[localdata.REGISTERED_OUTPOSTS_C_NAME].upper()}:\n\t{r[localdata.REGISTERED_OUTPOSTS_C_CONTEXT]}"
        count += 1
    return str

#mandatory
msg = [
    lambda: 
        "PRESS NUMBER TO REMOVE OUTPOST:\n"
        "----------------------------------\n"
        f"{get_outposts_list()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}