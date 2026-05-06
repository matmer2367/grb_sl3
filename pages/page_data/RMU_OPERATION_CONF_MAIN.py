# MANDATORY
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
# Important
import functions
from gamedata import region, teammates
import localdata
# Nice to have
from ..bcolors import bcolors

selected_outpost_id = -1

TRAINING_UPGRADES_C_NAME = 0
TRAINING_UPGRADES_C_RESSOURCE_PRICE = 1
TRAINING_UPGRADES_R_LENGHT = TRAINING_UPGRADES_C_RESSOURCE_PRICE+1
training_upgrades = [
    "reload skill", "CNTR:50",
    "no injuries", "CNTR:600",
    "special abilities", "TCH:1500",
    "cqc abilities", "CNTR:160",
    "minimap + enemy symbols", "TCH:1700",
    "minimap + enemy clouds", "TCH:3000",
    "hud enemy markers", "TCH:5000",
    "detection senses", "CNTR:50,CL:80,TCH:150",
    "warning messages", "TCH:750",
    "optical camouflage", "TCH:800",
    "max stamina endurance", "CNTR:50,CL:50,MED:50",
    "nightvision", "CNTR:50,TCH:60",
    "drone", "CNTR:50,TCH:180",
    "secondary weapon slot", "CNTR:150,CL:35"
]

included_training_upgrades_ids = []

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_OPERATION_CONF_OUTPOSTS"
        if result.result == "c":
            # MAKE CHECKS IF FORM IS VALID
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        global included_training_upgrades_ids
        usr_in = result.result
        if training_upgrades.__len__()//TRAINING_UPGRADES_R_LENGHT > usr_in >= 0:
            if usr_in not in included_training_upgrades_ids:
                included_training_upgrades_ids.append(usr_in)
            else:
                included_training_upgrades_ids.pop(included_training_upgrades_ids.index(usr_in))
            self.next_prompt_id = "RMU_OPERATION_CONF_MAIN"

    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_weapon_information_list():
    str = ""

    return str

def get_operation_info() -> str:
    str = ""
    if selected_outpost_id != -1:
        region_id = localdata.registered_outposts[selected_outpost_id*localdata.REGISTERED_OUTPOSTS_R_LENGTH+localdata.REGISTERED_OUTPOSTS_C_REGION_ID]
        str += f"- REGION: [{region.data[region_id*region.R_LENGTH+region.C_NAME].upper()}]\n"
        str += f"- TARGET OUTPOST: [{localdata.registered_outposts[selected_outpost_id*localdata.REGISTERED_OUTPOSTS_R_LENGTH+localdata.REGISTERED_OUTPOSTS_C_NAME].upper()}]\n"
        str += f"- ADDITIONAL NOTES: {localdata.registered_outposts[selected_outpost_id*localdata.REGISTERED_OUTPOSTS_R_LENGTH+localdata.REGISTERED_OUTPOSTS_C_CONTEXT]}\n"
    return str

def get_list_upgradables() -> str:
    global included_training_upgrades_ids
    str = ""
    count = 0
    for u in functions.data_iterate_set(training_upgrades, TRAINING_UPGRADES_R_LENGHT):
        if count in included_training_upgrades_ids:
            str += f"{bcolors.GREEN}[{count}] {u[TRAINING_UPGRADES_C_NAME].upper()} - ({u[TRAINING_UPGRADES_C_RESSOURCE_PRICE]}){bcolors.ENDC}\n"
        else:
            str += f"[{count}] {u[TRAINING_UPGRADES_C_NAME].upper()} - ({u[TRAINING_UPGRADES_C_RESSOURCE_PRICE]})\n"
        count += 1
        if count == 13:
            continue
    return str

def get_total_cost_string() -> str:
    # iterate trough selected additionals
    return "BASE COST: (CNTR:150)"

#mandatory
msg = [
    lambda: 
        f"{functions.get_score_overview_store_string()}\n"
        "----------------------------------------------\n"
        "START CONFIG\n"
        "................................\n"
        "OPERATION:\n"
        f"{get_operation_info()}"
        "................................\n"
        "ADDITIONAL TEMPRARY UPGRADES (PRESS NUMBER TO INCLUDE):\n"
        f"{get_list_upgradables()}"
        "................................\n"
        f"{get_total_cost_string()}"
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
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0,99999)]}