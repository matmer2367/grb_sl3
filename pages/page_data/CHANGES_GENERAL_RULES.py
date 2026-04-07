import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from gamedata.unlockings_data import data
from gamedata.utils import character, rules
from ..bcolors import bcolors

next_id = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "d":
            self.next_prompt_id = next_id
        if result.result == "p":
            self.next_prompt_id = "CHANGES_SETTINGS"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_general_rules_string():
    res = ""
    unlock_data = gamedata.shared.unlocking_data
    string_table_keybind = rules.RuleGeneral.boolean_string_table_keystates
    string_table_switchstate = rules.RuleGeneral.boolean_string_table_switchstates
    paths_table = rules.RuleGeneral.string_setting_paths
    
    settings = [
        [rules.RuleGeneral.SETTING_CAN_USE_DRONE, string_table_keybind[unlock_data.general_rules.can_use_drone], unlock_data.general_rules.can_use_drone],
        [rules.RuleGeneral.SETTING_CAN_USE_NIGHTVISION, string_table_keybind[unlock_data.general_rules.can_use_nightvision], unlock_data.general_rules.can_use_nightvision],
        [rules.RuleGeneral.SETTING_CAN_OPEN_MAP, string_table_keybind[unlock_data.general_rules.can_open_map], unlock_data.general_rules.can_open_map],
        [rules.RuleGeneral.SETTING_CAN_USE_OPTICAL_CAMOUFLAGE, string_table_keybind[unlock_data.general_rules.can_use_optical_camouflage], unlock_data.general_rules.can_use_optical_camouflage],
        [rules.RuleGeneral.SETTING_CAN_GRAB_ENEMIES, string_table_keybind[unlock_data.general_rules.can_grab_enemies], unlock_data.general_rules.can_grab_enemies],
        [rules.RuleGeneral.SETTING_CAN_USE_CLOSE_COMBAT, string_table_keybind[unlock_data.general_rules.can_use_close_combat], unlock_data.general_rules.can_use_close_combat],
        [rules.RuleGeneral.SETTING_CAN_USE_CLASS_TECHNIQUE, string_table_keybind[unlock_data.general_rules.can_use_class_technique], unlock_data.general_rules.can_use_class_technique],
        [rules.RuleGeneral.SETTING_CAN_MARK_SYNCSHOT, string_table_keybind[unlock_data.general_rules.can_mark_syncshot], unlock_data.general_rules.can_mark_syncshot],
        
        [rules.RuleGeneral.SETTING_ENEMY_DRONES_ARE_PRESENT, string_table_switchstate[unlock_data.general_rules.worlparams.enemy_drones_are_present], unlock_data.general_rules.worlparams.enemy_drones_are_present],
        [rules.RuleGeneral.SETTING_AZRAEL_PATROULS_ARE_ACTIVE, string_table_switchstate[unlock_data.general_rules.worlparams.azrael_patrouls_are_active], unlock_data.general_rules.worlparams.azrael_patrouls_are_active],
        [rules.RuleGeneral.SETTING_HELICOPTER_PATROULS_ARE_ACTIVE, string_table_switchstate[unlock_data.general_rules.worlparams.helicopter_patrouls_are_active], unlock_data.general_rules.worlparams.helicopter_patrouls_are_active],
        [rules.RuleGeneral.SETTING_OPERATION_AMBER_SKY_IS_ACTIVE, string_table_switchstate[unlock_data.general_rules.worlparams.operation_amber_sky_is_active], unlock_data.general_rules.worlparams.operation_amber_sky_is_active],
    ]
    
    for setting in settings:
        res += "- "+paths_table[setting[0]]+"\n"+"=> ".rjust(5)+(bcolors.GREEN if setting[2] else bcolors.RED)+bcolors.UNDERLINE+bcolors.BOLD+setting[1]+bcolors.ENDC+"\n"
    
    return res

def get_general_rules_changes() -> str:
    if gamedata.shared.unlocking_changes is None or gamedata.shared.unlocking_changes.general_rules.__len__() == 0:
        return "THERE ARE NO PENDING CHANGES"
    res = ""
    for wt in gamedata.shared.unlocking_changes.general_rules:
        res += wt.get_message()+"\n"
    return res

#mandatory
msg = [
    lambda:
        "---GENERAL RULES:--------------------------------------------------------\n"
        f"{get_general_rules_string()}"
        "---GENERAL CHANGES:------------------------------------------------------\n"
        f"{get_general_rules_changes()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "NOTICE NEW GAME",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.PREVIOUS,
            console_prompt.templates.PromptKeyOptionsTemplate.DONE
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}