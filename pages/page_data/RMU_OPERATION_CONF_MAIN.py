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
teammates_included = []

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
    "weapon slots", "CNTR:150,CL:35"
]

active_training_upgrades = []

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "w":
            self.next_prompt_id = "RMU_OPERATION_CONF_WEAPONS"
        if result.result == "o":
            self.next_prompt_id = "RMU_OPERATION_CONF_OUTPOSTS"
        if result.result == "t":
            self.next_prompt_id = "RMU_OPERATION_CONF_TEAMEMBERS"
        if result.result == "a":
            self.next_prompt_id = "RMU_MENUE"
        

    def handleOptionInput(self, result: UserInputResult):
        pass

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
        str += f"- OUTPOST: [{localdata.registered_outposts[selected_outpost_id*localdata.REGISTERED_OUTPOSTS_R_LENGTH+localdata.REGISTERED_OUTPOSTS_C_NAME].upper()}]\n"
        str += f"- ADDITIONAL NOTES: [{localdata.registered_outposts[selected_outpost_id*localdata.REGISTERED_OUTPOSTS_R_LENGTH+localdata.REGISTERED_OUTPOSTS_C_CONTEXT]}]\n"
    return str

def get_teamemebers_screen() -> str:
    str = ""
    str += "TEAMEMBERS: [t]\n"
    for t_id in teammates_included:
        str += f"- {teammates.data[t_id*teammates.R_LENGTH+teammates.C_NAME].upper()}\n"
    return str

def get_total_cost_string() -> str:
    pass

#mandatory
msg = [
    lambda: 
        "MAIN CONFIGURATION FOR OPERATION:\n"
        "................................\n"
        "WEAPONS: [w]\n"
        f"{get_weapon_information_list()}"
        "................................\n"
        "SELECT OPERATION: [o]\n"
        f"{get_operation_info()}"
        "................................\n"
        f"{get_teamemebers_screen()}"
        "................................\n"
        "TRAINING: [a]\n"
        "................................\n"
        f"{get_total_cost_string()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("w"), userInput.CharCondition("o"), userInput.CharCondition("t"), userInput.CharCondition("a")]}