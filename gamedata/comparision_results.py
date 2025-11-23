from .bcolors import bcolors
from typing import List
from .utils.rules import ArmoryRule, InterfaceRule, RuleGeneral, TacticRule

class RuleComparisonResult:
    MODE_IS_DOWNGRADED = 0
    MODE_IS_UPGRADED = 1
    MODE_IS_REMOVED = 2
    MODE_IS_ADDED = 3
    MODE_IS_CHANGED = 4
    MODE_IS_ACTIVATED = 5
    MODE_IS_DEACTIVATED = 6
    
    def __init__(self, mode: int):
        self.mode = mode
    
    def mode_is_higher(self) -> bool:
        return self.mode == self.MODE_IS_ADDED or self.mode == self.MODE_IS_UPGRADED or self.mode == self.MODE_IS_ACTIVATED
    
    def mode_is_lower(self) -> bool:
        return self.mode == self.MODE_IS_REMOVED or self.mode == self.MODE_IS_DOWNGRADED or self.mode == self.MODE_IS_DEACTIVATED
    
    def mode_is_changed(self) -> bool:
        return self.mode == self.MODE_IS_CHANGED
    
    def get_message(self) -> str:
        return ""

class CosmeticsComparisionResult(RuleComparisonResult):
    def __init__(self, mode, new_cosmetic: str, cosmetic_type: str):
        super().__init__(mode)
        self.new_cosmetic = new_cosmetic
        self.cosmetic_type = cosmetic_type
    
    def get_message(self):
        if self.mode == self.MODE_IS_UPGRADED:
            return f"A better cosmetic has to be applied for {self.cosmetic_type}: {bcolors.GREEN}{self.new_cosmetic}{bcolors.ENDC}"
        
        if self.mode == self.MODE_IS_DOWNGRADED:
            return f"You have to change your cosmetic for {self.cosmetic_type}: {bcolors.YELLOW}{self.new_cosmetic}{bcolors.ENDC}"
        
        if self.mode == self.MODE_IS_CHANGED:
            return f"You have to change your cosmetic for {self.cosmetic_type} and set it to {bcolors.YELLOW}{self.new_cosmetic}{bcolors.ENDC}"
        
        if self.mode == self.MODE_IS_REMOVED:
            return f"You have to remove your cosmetic for {self.cosmetic_type} and set it to {bcolors.RED}{self.new_cosmetic}{bcolors.ENDC}"

class AllowedWeaponsComparisionResult(RuleComparisonResult):
    def __init__(self, mode, weapon_types: List[int]):
        super().__init__(mode)
        self.weapon_types = weapon_types
    
    def get_list_of_weapon_types_as_string(self, color: str, ljust_amt: int = 5):
        result = ""
        for wt in self.weapon_types:
            result += "\n".ljust(ljust_amt)+f"{color}{ArmoryRule.WeaponTypes.string_table[wt]}{bcolors.ENDC}"
        result += "\n"
        return result
    
    def get_message(self):
        if self.mode == self.MODE_IS_ADDED:
            return f"Weapontypes are permitted:{self.get_list_of_weapon_types_as_string(bcolors.GREEN)}"
        if self.mode == self.MODE_IS_REMOVED:
            return f"Weapontypes are not permitted anymore:{self.get_list_of_weapon_types_as_string(bcolors.RED)}"

class WeaponRuleComparisionResult(RuleComparisonResult):
    CHANGE_OPTICS = 0
    CHANGE_SILENCER = 1
    CHANGE_LASER = 2
    
    def __init__(self, mode, weapon_type: int, change_type: int, optics: list = []):
        super().__init__(mode)
        self.weapon_type = weapon_type
        self.change_type = change_type
        self.optics = optics
    
    def get_weapon_type_str(self):
        return ArmoryRule.WeaponTypes.string_table[self.weapon_type]
    
    def get_string_optics_list(self, color: str) -> str:
        res = ""
        for o_id in self.optics:
            res += f"\n\t{color}{ArmoryRule.OpticTypes.string_table[o_id]}{bcolors.ENDC}"
        return res
    
    def get_optics_message(self, mode: int):
        if mode == self.MODE_IS_ADDED:
            return f"New optics are permitted for {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC}:"+self.get_string_optics_list(bcolors.GREEN)
        if mode == self.MODE_IS_REMOVED:
            return f"Optics are no longer permitted for {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC}:"+self.get_string_optics_list(bcolors.RED)
    
    def get_silencer_message(self, mode: int):
        if mode == self.MODE_IS_ADDED or mode == self.MODE_IS_UPGRADED:
            return f"For {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC} new attachment is permitted: {bcolors.GREEN}SILENCER{bcolors.ENDC}"
        if mode == self.MODE_IS_REMOVED or mode == self.MODE_IS_DOWNGRADED:
            return f"For {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC} attachment is no longer permitted: {bcolors.RED}SILENCER{bcolors.ENDC}"
    
    def get_laser_message(self, mode: int):
        if mode == self.MODE_IS_ADDED or mode == self.MODE_IS_UPGRADED:
            return f"For {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC} new attachment is permitted: {bcolors.GREEN}LASER{bcolors.ENDC}"
        if mode == self.MODE_IS_REMOVED or mode == self.MODE_IS_DOWNGRADED:
            return f"For {bcolors.CYAN}{self.get_weapon_type_str()}{bcolors.ENDC} attachment is no longer permitted: {bcolors.RED}LASER{bcolors.ENDC}"
    
    def get_message(self):
        if self.change_type == self.CHANGE_OPTICS:
            return self.get_optics_message(self.mode)
        if self.change_type == self.CHANGE_SILENCER:
            return self.get_silencer_message(self.mode)
        if self.change_type == self.CHANGE_LASER:
            return self.get_laser_message(self.mode)

class TacticalSettingsComparisionResult(RuleComparisonResult):
    def __init__(self, mode, id_type: int, new_setting: int):
        super().__init__(mode)
        self.id_type = id_type
        self.new_setting = new_setting
    
    def get_primary_weapon_slots_option_string(self):
        return TacticRule.PrimaryWeaponSlots.string_mode[self.new_setting]

    def get_bandages_option_string(self):
        return TacticRule.Bandages.string_mode[self.new_setting]
    
    def get_injuries_option_string(self):
        return TacticRule.Injuries.string_mode[self.new_setting]
    
    def get_endurance_option_string(self):
        return TacticRule.Endurance.string_mode[self.new_setting]
    
    def get_regeneration_option_string(self):
        return TacticRule.Regeneration.string_mode[self.new_setting]
    
    def get_reloadingmode_option_string(self):
        return TacticRule.Reloading.string_mode[self.new_setting]
    
    def get_nightime_ambience_option_string(self):
        return TacticRule.NighttimeAmbience.string_mode[self.new_setting]
    
    def get_teammates_abilities_option_string(self):
        return TacticRule.TeammatesAbilities.string_mode[self.new_setting]
    
    def get_teammates_number_option_string(self):
        return TacticRule.TeammatesNumber.string_mode[self.new_setting]
    
    def get_message(self):
        option_string = ""
        if self.id_type == TacticRule.TYPE_PRIMARYWEAPONSLOTS:
            option_string = self.get_primary_weapon_slots_option_string()
        if self.id_type == TacticRule.TYPE_BANDAGES:
            option_string = self.get_bandages_option_string()
        if self.id_type == TacticRule.TYPE_INJURIES:
            option_string = self.get_injuries_option_string()
        if self.id_type == TacticRule.TYPE_ENDURANCE:
            option_string = self.get_endurance_option_string()
        if self.id_type == TacticRule.TYPE_REGENERATION:
            option_string = self.get_regeneration_option_string()
        if self.id_type == TacticRule.TYPE_RELOADING:
            option_string = self.get_reloadingmode_option_string()
        if self.id_type == TacticRule.TYPE_NIGHTTIME_AMBIENCE:
            option_string = self.get_nightime_ambience_option_string()
        if self.id_type == TacticRule.TYPE_TEAMMATEABILITIES:
            option_string = self.get_teammates_abilities_option_string()
        if self.id_type == TacticRule.TYPE_TEAMMATES_NUMBER:
            option_string = self.get_teammates_number_option_string()
        
        return f"{TacticRule.settings_path_table[self.id_type]} => {bcolors.GREEN if self.mode_is_higher() else bcolors.RED}{option_string}{bcolors.ENDC}"

class InterfaceSettingComparisionResult(RuleComparisonResult):
    def __init__(self, mode, id_type: int, setting: int):
        super().__init__(mode)
        self.id_type = id_type
        self.setting = setting
    
    def get_settings_path_string(self) -> str:
        return InterfaceRule.settings_path_table[self.id_type]
    
    def get_setting_string(self) -> str:
        return InterfaceRule.string_settings[self.setting]
    
    def get_message(self):
        return f"{self.get_settings_path_string()} => {bcolors.GREEN if self.mode_is_higher() else bcolors.RED}{self.get_setting_string()}{bcolors.ENDC}"

class GeneralRulesComparisionResult(RuleComparisonResult):
    def __init__(self, mode, setting_type: int, key_name: str):
        super().__init__(mode)
        self.setting_type = setting_type
        self.key_name = key_name
    
    def get_settings_path_string(self):
        return RuleGeneral.string_setting_paths[self.setting_type]
    
    def get_message(self):
        return f"{self.get_settings_path_string()} => {bcolors.GREEN if self.mode_is_higher() else bcolors.RED}{self.key_name}{bcolors.ENDC}"