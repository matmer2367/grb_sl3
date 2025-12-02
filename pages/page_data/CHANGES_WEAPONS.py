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
            self.next_prompt_id = "CHANGES_SETTINGS"
        if result.result == "p":
            self.next_prompt_id = prev_id

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_allowed_weapons_string() -> str:
    res = ""
    for aw in gamedata.shared.unlocking_data.allowed_weapons:
        res += f"{bcolors.GREEN}{rules.ArmoryRule.WeaponTypes.string_table[aw]}{bcolors.ENDC}\n"
    return res

def get_weapon_rules() -> str:
    res = ""
    wep_rules = [
        gamedata.shared.unlocking_data.weapon_rules.hfw,
        gamedata.shared.unlocking_data.weapon_rules.stg,
        gamedata.shared.unlocking_data.weapon_rules.psg,
        gamedata.shared.unlocking_data.weapon_rules.lmg,
        gamedata.shared.unlocking_data.weapon_rules.mp,
        gamedata.shared.unlocking_data.weapon_rules.ssg,
        gamedata.shared.unlocking_data.weapon_rules.sf
    ]
    for r in wep_rules:
        wt_permitted = r.weapon_type in gamedata.shared.unlocking_data.allowed_weapons
        laser_allowed = r.laser_alowed
        silencer_allowed = r.silencer_alowed
        res += (bcolors.BOLD+rules.ArmoryRule.WeaponTypes.string_table[r.weapon_type]+bcolors.ENDC+":").ljust(13)+(bcolors.RED+"[FORBIDDEN]"+bcolors.ENDC if not wt_permitted else "")+"\n"
        if not wt_permitted:
            continue
        res += f"- USAGE:".ljust(12)+(bcolors.GREEN if wt_permitted else bcolors.RED)+("[PERMITTED]" if wt_permitted else "[FORBIDDEN]")+bcolors.ENDC+"\n"
        res += f"- SILENCER:".ljust(12)+(bcolors.GREEN if silencer_allowed else bcolors.RED)+("[PERMITTED]" if silencer_allowed else "[FORBIDDEN]")+bcolors.ENDC+"\n"
        res += f"- LASER:".ljust(12)+(bcolors.GREEN if laser_allowed else bcolors.RED)+("[PERMITTED]" if laser_allowed else "[FORBIDDEN]")+bcolors.ENDC+"\n"
        res += f"- OPTICS PERMITTED:\n"
        if r.alowed_optics.__len__() == 0:
            res += "- ".rjust(5)+bcolors.RED+f"[NONE]"+bcolors.ENDC+"\n"
        for op in r.alowed_optics:
            res += "- ".rjust(5)+bcolors.GREEN+f"[{rules.ArmoryRule.OpticTypes.string_table[op]}]"+bcolors.ENDC+"\n"
    return res

def get_weapon_changes() -> str:
    if gamedata.shared.unlocking_changes is None or (gamedata.shared.unlocking_changes.allowed_weapons.__len__() == 0 and gamedata.shared.unlocking_changes.weapon_rules.__len__() == 0):
        return "THERE ARE NO PENDING CHANGES"
    res = ""
    for wt in gamedata.shared.unlocking_changes.allowed_weapons:
        res += wt.get_message()
    res += "--------------------------------------------"
    if gamedata.shared.unlocking_changes.weapon_rules.__len__() != 0:
        for wt in gamedata.shared.unlocking_changes.weapon_rules:
            res += "\n"+wt.get_message()
    return res

#mandatory
msg = [
    lambda:
        "---WEAPON RULES:-----------------------------------------------------------\n"
        f"{get_weapon_rules()}"
        "---CHANGES:------------------------------------------------------------\n"
        f"{get_weapon_changes()}"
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