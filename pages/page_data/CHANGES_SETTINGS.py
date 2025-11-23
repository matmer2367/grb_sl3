import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from gamedata.unlockings_data import data
from gamedata.utils import character, rules
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "CHANGES_GENERAL_RULES"
        if result.result == "p":
            self.next_prompt_id = "CHANGES_WEAPONS"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_settings_list() -> str:
    res = ""
    type_str_table = rules.TacticRule.settings_path_table
    tact_setting = gamedata.shared.unlocking_data.tactical_settings
    
    setting_rules = [
        (type_str_table[tact_setting.primary_weapon_slots.id_type], tact_setting.primary_weapon_slots.rule, rules.TacticRule.PrimaryWeaponSlots.string_mode),
        (type_str_table[tact_setting.bandages.id_type], tact_setting.bandages.rule, rules.TacticRule.Bandages.string_mode),
        (type_str_table[tact_setting.injuries.id_type], tact_setting.injuries.rule, rules.TacticRule.Injuries.string_mode),
        (type_str_table[tact_setting.endurance.id_type], tact_setting.endurance.rule, rules.TacticRule.Endurance.string_mode),
        (type_str_table[tact_setting.regeneration.id_type], tact_setting.regeneration.rule, rules.TacticRule.Regeneration.string_mode),
        (type_str_table[tact_setting.reloading.id_type], tact_setting.reloading.rule, rules.TacticRule.Reloading.string_mode),
        (type_str_table[tact_setting.nighttime_ambience.id_type], tact_setting.nighttime_ambience.rule, rules.TacticRule.NighttimeAmbience.string_mode),
        (type_str_table[tact_setting.teammates_abilities.id_type], tact_setting.teammates_abilities.rule, rules.TacticRule.TeammatesAbilities.string_mode),
        (type_str_table[tact_setting.teammates_number.id_type], tact_setting.teammates_number.rule, rules.TacticRule.TeammatesNumber.string_mode)
    ]
    
    for sr in setting_rules:
        res += "- "+sr[0]+" => "+bcolors.GREEN+sr[2][sr[1]]+bcolors.ENDC+"\n"
    
    return res

def get_interface_settings_list() -> str:
    res = ""
    type_str_table = rules.InterfaceRule.settings_path_table
    string_modes_table = rules.InterfaceRule.string_modes
    settings_table = rules.InterfaceRule.string_settings
    
    interface_setting = gamedata.shared.unlocking_data.interface_settings
    
    rule_table = [
        (type_str_table[interface_setting.combat.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_CROSSHAIR], string_modes_table[interface_setting.combat.crosshair]),
                (settings_table[rules.InterfaceRule.SETTING_HITMARKER], string_modes_table[interface_setting.combat.hitmarker]),
                (settings_table[rules.InterfaceRule.SETTING_ENDURANCE], string_modes_table[interface_setting.combat.endurance]),
                (settings_table[rules.InterfaceRule.SETTING_WEAPON_OBJECT_VIEW], string_modes_table[interface_setting.combat.weapon_object_view]),
                (settings_table[rules.InterfaceRule.SETTING_GADGED_INFORMATION], string_modes_table[interface_setting.combat.gadged_information]),
                (settings_table[rules.InterfaceRule.SETTING_CLASS_TECHNIQUE], string_modes_table[interface_setting.combat.class_technque])
            ]),
        (type_str_table[interface_setting.mission_reminder.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_REMINDER], string_modes_table[interface_setting.mission_reminder.reminder])
            ]),
        (type_str_table[interface_setting.warnings.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_DETECTION_VIEW], string_modes_table[interface_setting.warnings.detection_view]),
                (settings_table[rules.InterfaceRule.SETTING_WARNINGS], string_modes_table[interface_setting.warnings.warnings])
            ]),
        (type_str_table[interface_setting.loot.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_MARKING], string_modes_table[interface_setting.loot.marking]),
                (settings_table[rules.InterfaceRule.SETTING_SHADER], string_modes_table[interface_setting.loot.shader]),
                (settings_table[rules.InterfaceRule.SETTING_NOTIFICATION], string_modes_table[interface_setting.loot.notification])
            ]),
        (type_str_table[interface_setting.exp.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_EXP_MODULE], string_modes_table[interface_setting.exp.exp_module])
            ]),
        (type_str_table[interface_setting.marking.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_ENEMIES], string_modes_table[interface_setting.marking.enemies]),
                (settings_table[rules.InterfaceRule.SETTING_ALLIES], string_modes_table[interface_setting.marking.allies]),
                (settings_table[rules.InterfaceRule.SETTING_TEAMMATES], string_modes_table[interface_setting.marking.teammates]),
                (settings_table[rules.InterfaceRule.SETTING_OBJECTION_GOALS], string_modes_table[interface_setting.marking.objection_goals]),
                (settings_table[rules.InterfaceRule.SETTING_COMMUNICATION], string_modes_table[interface_setting.marking.communication]),
                (settings_table[rules.InterfaceRule.SETTING_ALARM_SYMBOL], string_modes_table[interface_setting.marking.alarm_symbol]),
                (settings_table[rules.InterfaceRule.SETTING_PLACES], string_modes_table[interface_setting.marking.places])
            ]),
        (type_str_table[interface_setting.map.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_MINIMAP], string_modes_table[interface_setting.map.minimap]),
                (settings_table[rules.InterfaceRule.SETTING_MINIMAP_PULSE_CLOUD], string_modes_table[interface_setting.map.minimap_pulse_cloud]),
                (settings_table[rules.InterfaceRule.SETTING_MINIMAP_ENEMY_SYMBOL], string_modes_table[interface_setting.map.minimap_enemy_symbol]),
                (settings_table[rules.InterfaceRule.SETTING_MINIMAP_ALLIES_SYMBOL], string_modes_table[interface_setting.map.minimap_allies_symbol])
            ]),
        (type_str_table[interface_setting.coop_view.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_COOP_MODULE], string_modes_table[interface_setting.coop_view.coop_module])
            ]),
        (type_str_table[interface_setting.reminder_place.id_type], [
                (settings_table[rules.InterfaceRule.SETTING_CURRENT_PLACE], string_modes_table[interface_setting.reminder_place.current_place])
            ])
    ]
    
    for sr in rule_table:
        res += "- "+sr[0]+"\n"
        for opt in sr[1]:
            res += "- ".rjust(5)+opt[0]+" => "+bcolors.UNDERLINE+bcolors.BOLD+opt[1]+bcolors.ENDC+"\n"
    
    return res

def get_changes_tactical_settings() -> str:
    if gamedata.shared.unlocking_changes is None or gamedata.shared.unlocking_changes.tactical_settings.__len__() == 0:
        return "THERE ARE NO PENDING CHANGES\n"
    res = ""
    for wt in gamedata.shared.unlocking_changes.tactical_settings:
        res += wt.get_message()+"\n"
    return res

def get_changes_interface_settings() -> str:
    if gamedata.shared.unlocking_changes is None or gamedata.shared.unlocking_changes.interface_settings.__len__() == 0:
        return "THERE ARE NO PENDING CHANGES\n"
    res = ""
    for wt in gamedata.shared.unlocking_changes.interface_settings:
        res += wt.get_message()+"\n"
    return res

#mandatory
msg = [
    lambda:
        "---TACTICAL SETTINGS:---------------------------------------------------------\n"
        f"{get_settings_list()}"
        "---INTERFACE SETTINGS:--------------------------------------------------------\n"
        f"{get_interface_settings_list()}"
        "---TACTICAL SETTINGS CHANGES--------------------------------------------------\n"
        f"{get_changes_tactical_settings()}"
        "---INTERFACE SETTINGS CHANGES-------------------------------------------------\n"
        f"{get_changes_interface_settings()}"
        "------------------------------------------------------------------------------"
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