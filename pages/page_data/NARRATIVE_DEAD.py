import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from gamedata.unlockings_data import data
from pages.page_data import SERVICE_BIWAK_REGISTER_KILLS_PIVOT
from . import CHANGES_WEAPONS, START_SCREEN_COSMETICS, CHANGES_GENERAL_RULES
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "CHANGES_WEAPONS"
            CHANGES_WEAPONS.prev_id = "NARRATIVE_DEAD"
            CHANGES_GENERAL_RULES.next_id = "SERVICE_BIWAK_REGISTER_KILLS_PIVOT"
            SERVICE_BIWAK_REGISTER_KILLS_PIVOT.next_id = "RMU_MENUE"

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

def get_cosmetics_changes_list() -> str:
    if gamedata.shared.unlocking_changes is None:
        return "THERE ARE NO COSMETIC CHANGES TO APPLY"
    res = ""
    for c in gamedata.shared.unlocking_changes.cosmetics:
        res += f"{c.get_message()}\n"
    return res

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        f"SCORE TOTAL: {bcolors.CYAN}{gamedata.shared.get_score_total()}{bcolors.ENDC}\n"
        f"HIGHSCORE: {bcolors.CYAN}{gamedata.shared.get_highscore()}{bcolors.ENDC}\n"
        "------------------------------------------------------\n"
        "1. Open the map\n"
        "2. go to a biwak in SINKING COUNTRY or FEN BOG\n"
        "3. Open your biwak tent\n"
        "4. Press K on your keyboard to open character customization\n"
        "---COSMETICS--------------------------------------------------------\n"
        f"{START_SCREEN_COSMETICS.get_cosmetics_list()}"
        "---CHANGES--------------------------------------------------------\n"
        f"{get_cosmetics_changes_list()}"
        "---------------------------------------------------------------\n"
        "7. Go into armory screen and unequip every Weapon and clothing you have and equip the weakest you currently have\n"
        "8. Go into the biwak shop and sell everything you have\n"
        "9. Check in your inventory if you have still anything to throw away and thus make it happen\n"
        f"10. Go to Biwak shop and purchase a {bcolors.BLUE}HDF{bcolors.ENDC} model {bcolors.GREEN}M1911{bcolors.ENDC}\n"
        "11. Sleep until the nearest time below 12:00 am\n"
        "Thank you\n"
        "Now please spend at least one night on your biwak\n"
        "until the sun rises (Wake up in the morning)\n\n"
        "After that you are ready to continue your journey!\n"
        "GOOD LUCK!"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}