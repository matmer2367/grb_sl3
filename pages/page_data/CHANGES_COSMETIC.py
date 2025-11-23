import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from gamedata.unlockings_data import data
from gamedata.utils import character, rules
from ..bcolors import bcolors

prev_id = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "CHANGES_WEAPONS"
        if result.result == "p":
            self.next_prompt_id = prev_id

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_cosmetics_list() -> str:
    just = 15
    if gamedata.shared.unlocking_data is None:
        return "THERE ARE NO COSMETIC CHANGES TO APPLY"
    res = ""
    res += "OPERATOR".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_OPERATOR)}\n"+bcolors.ENDC
    res += "HAIR".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_HAIR)}\n"+bcolors.ENDC
    res += "HAIR COLOR".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_HAIR_COLOR)}\n"+bcolors.ENDC
    res += "EYE COLOR".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_EYE_COLOR)}\n"+bcolors.ENDC
    res += "BEARD".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_BEARD)}\n"+bcolors.ENDC
    res += "CLOTHING COLOR".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_CLOTHING_COLOR)}\n"+bcolors.ENDC
    res += "HEAD".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_HEAD)}\n"+bcolors.ENDC
    res += "VEST".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_VEST)}\n"+bcolors.ENDC
    res += "HANDS".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_HANDS)}\n"+bcolors.ENDC
    res += "PANTS".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_PANTS)}\n"+bcolors.ENDC
    res += "BOOTS".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_BOOTS)}\n"+bcolors.ENDC
    res += "HEADSET".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_HEADSET)}\n"+bcolors.ENDC
    res += "GLASSES".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_GLASSES)}\n"+bcolors.ENDC
    res += "BACKPACK".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_BACKPACK)}\n"+bcolors.ENDC
    res += "TOP".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_TOP)}\n"+bcolors.ENDC
    res += "MASK".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_MASK)}\n"+bcolors.ENDC
    res += "PATCH".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_PATCH)}\n"+bcolors.ENDC
    res += "NIGHTGOGGLES".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_NIGHTGOGGLES)}\n"+bcolors.ENDC
    res += "KNIFE".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_KNIFE)}\n"+bcolors.ENDC
    res += "FACE DRAWING".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_FACE_DRAWING)}\n"+bcolors.ENDC
    res += "FACE DETAILS".ljust(just)+bcolors.BOLD+f"{gamedata.shared.unlocking_data.cosmetics.get_string(data.CosmeticsData.TYPE_FACE_DETAILS)}\n"+bcolors.ENDC
    return res

#mandatory
msg = [
    lambda:
        "---COSMETICS:-----------------------------------------------------------\n"
        f"{get_cosmetics_list()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "NOTICE NEW GAME",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.PREVIOUS,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}