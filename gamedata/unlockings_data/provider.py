import random

from gamedata.scoring import kills, score
from gamedata.scoretable import ScoreTableDataResult
from gamedata.unlockings_data.data import CosmeticsData, UnlockingsAndAssignedData
from gamedata.utils import rules


class UnlockingsDataProvider:
    def __init__(self, sc: score.ScoreController, kc: kills.KillCountController):
        self.score_controller = sc
        self.killcount_controller = kc
        self.current_rules: dict = None
        self.current_cosmetics: dict = None
        
        self.currentUnlockingsData: UnlockingsAndAssignedData = UnlockingsAndAssignedData()
    
    def clear_unlockings(self):
        self.current_rules = {
            "ARMORY": {
                    "ALLOWED_WEAPONS": [],
                    "WEAPON": []
                },
            "TACTICAL_SETTING": [],
            "INTERFACE_SETTING": [],
            "GENERAL": rules.RuleGeneral(
                        False,
                        False,
                        False,
                        False,
                        False,
                        False,
                        False,
                        False,
                        False,
                        False,
                        False
                    )
        }
        self.current_cosmetics = {}
        self.currentUnlockingsData.clear()
    
    def get_weapon_rule(self, type: rules.ArmoryRule.WeaponTypes) -> rules.ArmoryRule.WeaponRule:
        for wr in self.current_rules["ARMORY"]["WEAPON"]:
            weapon_rule: rules.ArmoryRule.WeaponRule = wr
            if weapon_rule.weapon_type == type:
                return weapon_rule
    
    def get_tactical_setting_of_type(self, id_type: int) -> rules.TacticRule.AEnumRuleClass:
        for s in self.current_rules["TACTICAL_SETTING"]:
            setting: rules.TacticRule.AEnumRuleClass = s
            if id_type == setting.id_type:
                return s
        return None
    
    def get_interface_setting_of_type(self, id_type: int) -> rules.InterfaceRule.SettingRule:
        for s in self.current_rules["INTERFACE_SETTING"]:
            setting: rules.InterfaceRule.SettingRule = s
            if id_type == setting.id_type:
                return s
        return None
    
    def get_general_rules(self) -> rules.RuleGeneral:
        return self.current_rules["GENERAL"]
    
    def add_to_rules(self, data: dict):
        for k, v1 in data.items():
            if k == "ARMORY":
                for k1, v2 in v1.items():
                    if k1 == "ALLOWED_WEAPONS":
                        # Every new Allowed Weapon list will be added to previous list
                        self.current_rules["ARMORY"]["ALLOWED_WEAPONS"].extend(v2)
                    elif k1 == "WEAPON":
                        # For every WeaponType the properties are OR gated
                        for nwr in v2:
                            new_weapon_rule: rules.ArmoryRule.WeaponRule = nwr
                            current_weapon_rule = self.get_weapon_rule(new_weapon_rule.weapon_type)
                            if current_weapon_rule is None:
                                self.current_rules["ARMORY"]["WEAPON"].append(new_weapon_rule.copy())
                                continue
                            current_weapon_rule.alowed_optics.extend(new_weapon_rule.alowed_optics.copy())
                            current_weapon_rule.laser_alowed = current_weapon_rule.laser_alowed or new_weapon_rule.laser_alowed
                            current_weapon_rule.silencer_alowed = current_weapon_rule.silencer_alowed or new_weapon_rule.silencer_alowed
            elif k == "TACTICAL_SETTING":
                #If Tactic_Setting Rule is not in list append, else set if higher then previously
                for s in v1:
                    new_setting: rules.TacticRule.AEnumRuleClass = s
                    current_setting: rules.TacticRule.AEnumRuleClass = self.get_tactical_setting_of_type(new_setting.id_type)
                    if current_setting is None:
                        self.current_rules["TACTICAL_SETTING"].append(new_setting.copy())
                    else:
                        current_setting.rule = max(current_setting.rule, new_setting.rule)
            elif k == "INTERFACE_SETTING":
                # set the new interface setting object if already in list, else append
                l: list = self.current_rules["INTERFACE_SETTING"]
                for s in v1:
                    new_setting: rules.InterfaceRule.SettingRule = s
                    current_setting: rules.InterfaceRule.SettingRule = self.get_interface_setting_of_type(new_setting.id_type)
                    if current_setting is not None:
                        l.remove(current_setting)
                    l.append(new_setting.copy()) 
            elif k == "GENERAL":
                # set new general setting object
                current_genrule: rules.RuleGeneral = self.current_rules["GENERAL"]
                new_genrule: rules.RuleGeneral = v1.copy()
                
                current_genrule.can_use_drone = current_genrule.can_use_drone or new_genrule.can_use_drone
                current_genrule.can_use_nightvision = current_genrule.can_use_nightvision or new_genrule.can_use_nightvision
                current_genrule.can_open_map = current_genrule.can_open_map or new_genrule.can_open_map
                current_genrule.can_use_optical_camouflage = current_genrule.can_use_optical_camouflage or new_genrule.can_use_optical_camouflage
                current_genrule.can_grab_enemies = current_genrule.can_grab_enemies or new_genrule.can_grab_enemies
                current_genrule.can_use_close_combat = current_genrule.can_use_close_combat or new_genrule.can_use_close_combat
                current_genrule.can_use_class_technique = current_genrule.can_use_class_technique or new_genrule.can_use_class_technique
                current_genrule.worlparams.enemy_drones_are_present = current_genrule.worlparams.enemy_drones_are_present or new_genrule.worlparams.enemy_drones_are_present
                current_genrule.worlparams.azrael_patrouls_are_active = current_genrule.worlparams.azrael_patrouls_are_active or new_genrule.worlparams.azrael_patrouls_are_active
                current_genrule.worlparams.helicopter_patrouls_are_active = current_genrule.worlparams.helicopter_patrouls_are_active or new_genrule.worlparams.helicopter_patrouls_are_active
                current_genrule.worlparams.operation_amber_sky_is_active = current_genrule.worlparams.operation_amber_sky_is_active or new_genrule.worlparams.operation_amber_sky_is_active
        
    def add_to_cosmetic(self, cosmetics: dict):
        # every new cosmetic rule will replace the old rule
        self.current_cosmetics.update(cosmetics)
    
    def update_unlockings_data(self):
        self.currentUnlockingsData.cosmetics.operator = self.get_cosmetic("OPERATOR")
        self.currentUnlockingsData.cosmetics.hair = self.get_cosmetic("HAIRSTYLE")
        self.currentUnlockingsData.cosmetics.hair_color = self.get_cosmetic("HAIRCOLOR")
        self.currentUnlockingsData.cosmetics.eye_color = self.get_cosmetic("EYECOLOR")
        self.currentUnlockingsData.cosmetics.beard = self.get_cosmetic("BEARDTYPE")
        self.currentUnlockingsData.cosmetics.clothing_color = self.get_cosmetic("CLOTHING_COLOR")
        self.currentUnlockingsData.cosmetics.head = self.get_cosmetic("HEAD")
        self.currentUnlockingsData.cosmetics.vest = self.get_cosmetic("VEST")
        self.currentUnlockingsData.cosmetics.hands = self.get_cosmetic("HANDS")
        self.currentUnlockingsData.cosmetics.pants = self.get_cosmetic("PANTS")
        self.currentUnlockingsData.cosmetics.boots = self.get_cosmetic("BOOTS")
        self.currentUnlockingsData.cosmetics.headset = self.get_cosmetic("HEADSET")
        self.currentUnlockingsData.cosmetics.glasses = self.get_cosmetic("GLASSES")
        self.currentUnlockingsData.cosmetics.backpack = self.get_cosmetic("BACKPACK")
        self.currentUnlockingsData.cosmetics.top = self.get_cosmetic("TOP")
        self.currentUnlockingsData.cosmetics.mask = self.get_cosmetic("MASK")
        self.currentUnlockingsData.cosmetics.patch = self.get_cosmetic("PATCH")
        self.currentUnlockingsData.cosmetics.nightgoggles = self.get_cosmetic("NIGHTGOGGLES")
        self.currentUnlockingsData.cosmetics.knife = self.get_cosmetic("KNIFE")
        self.currentUnlockingsData.cosmetics.face_drawing = self.get_cosmetic("FACE DRAWING")
        self.currentUnlockingsData.cosmetics.face_details = self.get_cosmetic("FACE DETAILS")
        
        self.currentUnlockingsData.allowed_weapons = self.current_rules["ARMORY"]["ALLOWED_WEAPONS"].copy()
        
        self.currentUnlockingsData.weapon_rules.hfw = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.HFW).copy()
        self.currentUnlockingsData.weapon_rules.lmg = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.LMG).copy()
        self.currentUnlockingsData.weapon_rules.mp = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.MP).copy()
        self.currentUnlockingsData.weapon_rules.psg = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.PSG).copy()
        self.currentUnlockingsData.weapon_rules.sf = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.SF).copy()
        self.currentUnlockingsData.weapon_rules.ssg = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.SSG).copy()
        self.currentUnlockingsData.weapon_rules.stg = self.get_weapon_rule(rules.ArmoryRule.WeaponTypes.STG).copy()
        
        self.currentUnlockingsData.tactical_settings.bandages = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_BANDAGES).copy()
        self.currentUnlockingsData.tactical_settings.endurance = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_ENDURANCE).copy()
        self.currentUnlockingsData.tactical_settings.injuries = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_INJURIES).copy()
        self.currentUnlockingsData.tactical_settings.nighttime_ambience = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_NIGHTTIME_AMBIENCE).copy()
        self.currentUnlockingsData.tactical_settings.primary_weapon_slots = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_PRIMARYWEAPONSLOTS).copy()
        self.currentUnlockingsData.tactical_settings.regeneration = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_REGENERATION).copy()
        self.currentUnlockingsData.tactical_settings.reloading = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_RELOADING).copy()
        self.currentUnlockingsData.tactical_settings.teammates_abilities = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_TEAMMATEABILITIES).copy()
        self.currentUnlockingsData.tactical_settings.teammates_number = self.get_tactical_setting_of_type(rules.TacticRule.TYPE_TEAMMATES_NUMBER).copy()
        
        self.currentUnlockingsData.interface_settings.combat = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_COMBAT).copy()
        self.currentUnlockingsData.interface_settings.mission_reminder = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_MISSION_REMINDER).copy()
        self.currentUnlockingsData.interface_settings.warnings = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_WARNINGS).copy()
        self.currentUnlockingsData.interface_settings.loot = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_LOOT).copy()
        self.currentUnlockingsData.interface_settings.exp = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_EXP).copy()
        self.currentUnlockingsData.interface_settings.marking = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_MARKING).copy()
        self.currentUnlockingsData.interface_settings.map = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_MAP).copy()
        self.currentUnlockingsData.interface_settings.coop_view = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_COOP_VIEW).copy()
        self.currentUnlockingsData.interface_settings.reminder_place = self.get_interface_setting_of_type(rules.InterfaceRule.TYPE_REMINDER_PLACE).copy()
        
        self.currentUnlockingsData.general_rules = self.get_general_rules().copy()
    
    def recieve_current_unlockings_data(self) -> UnlockingsAndAssignedData:
        self.update_unlockings_data()
        return self.currentUnlockingsData.copy()
    
    def update_current_raw_unlockings(self, score_table: ScoreTableDataResult):
        self.clear_unlockings()
        sc_score = self.score_controller.get_total()
        kc_score = self.killcount_controller.calculate_score_total()
        
        sc_table = score_table.score_credits.copy()
        kc_table = score_table.computational_scoreboard.copy()

        for k, v in sc_table.items():
            if sc_score >= k:
                for type, v2 in v.items():
                    if type == "RULE":
                        self.add_to_rules(v2)
                    elif type == "COSMETIC":
                        self.add_to_cosmetic(v2)
        
        for k, v in kc_table.items():
            if sc_score > 0 and kc_score/sc_score >= k:
                for type, v2 in v.items():
                    if type == "RULE":
                        self.add_to_rules(v2)
                    elif type == "COSMETIC":
                        self.add_to_cosmetic(v2)
    
    def get_cosmetic(self, type: str) -> int:
        return self.current_cosmetics[type]