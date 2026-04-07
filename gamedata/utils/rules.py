from utils import IOLoaderClass


class ArmoryRule:
    class OpticTypes:
        BUILT_IN_OPTIC = 0
        EXPS3 = 1
        COMPM4 = 2
        MICROT1 = 3
        SLX5 = 4
        TA31H = 5
        RED_DOT_SIGHT_RU = 6
        DIGITAL_OPTIC = 7
        PANORAMIC_SIGHT = 8
        EXPS3XG33 = 9
        TA31H = 10
        TARS101 = 11
        ACSS = 12
        DUAL_RANGE = 13
        T5XI = 14
        VC16 = 15
        LEUPOLD_HOLOSIGHT = 16
        MH1 = 17
        PALDIN_OPTIC = 18
        LONG_RANGE_FOV_RU = 19
        DOTSIGHT_RU_G33 = 20
        
        string_table = {
            BUILT_IN_OPTIC: "BUILT IN OPTIC",
            EXPS3: "EXPS3",
            COMPM4: "COMPM4",
            MICROT1: "MICROT1",
            SLX5: "SLX5",
            TA31H: "TA31H",
            RED_DOT_SIGHT_RU: "RED DOT SIGHT RU",
            DIGITAL_OPTIC: "DIGITAL OPTIC",
            PANORAMIC_SIGHT: "PANORAMIC SIGHT",
            EXPS3XG33: "EXPS3XG33",
            TA31H: "TA31H",
            TARS101: "TARS101",
            ACSS: "ACSS",
            DUAL_RANGE: "DUAL RANGE",
            T5XI: "T5XI",
            VC16: "VC16",
            LEUPOLD_HOLOSIGHT: "LEUPOLD HOLOSIGHT",
            MH1: "MH1",
            PALDIN_OPTIC: "PALADIN OPTIC",
            LONG_RANGE_FOV_RU: "LONG RANGE FOV RU",
            DOTSIGHT_RU_G33: "DOTSIGHT RU G33"
        }
            
    class OpticRule:
        def __init__(self, *optics: int):
            self.optics = optics

    class WeaponTypes:
        HFW = 0
        STG = 1
        PSG = 2
        LMG = 3
        MP = 4
        SSG = 5
        SF = 6
        
        string_table = {
            HFW: "HFW",
            STG: "STG",
            PSG: "PSG",
            LMG: "LMG",
            MP: "MP",
            SSG: "SSG",
            SF: "SF"
        }

    class WeaponRule:
        TYPE_TEST = 0
        
        def __init__(self, weapon_type: int, alowed_optics: list, silencer_alowed: bool = False, laser_alowed: bool = False):
            self.weapon_type = weapon_type
            self.alowed_optics = alowed_optics
            self.silencer_alowed = silencer_alowed
            self.laser_alowed = laser_alowed
        
        def copy(self):
            return ArmoryRule.WeaponRule(
                self.weapon_type,
                self.alowed_optics.copy(),
                self.silencer_alowed,
                self.laser_alowed
            )
        
        def __repr__(self) -> str:
            return f"WeaponRule(weapon_type={self.weapon_type}, alowed_optics={self.alowed_optics}, silencer_alowed={self.silencer_alowed}, laser_alowed={self.laser_alowed})"

class TacticRule:
    TYPE_PRIMARYWEAPONSLOTS = 0
    TYPE_BANDAGES = 1
    TYPE_INJURIES = 2
    TYPE_ENDURANCE = 3
    TYPE_REGENERATION = 4
    TYPE_RELOADING = 5
    TYPE_NIGHTTIME_AMBIENCE = 6
    TYPE_TEAMMATEABILITIES = 7
    TYPE_TEAMMATES_NUMBER = 8
    
    settings_path_table = {
        TYPE_PRIMARYWEAPONSLOTS: "SETTINGS => TACTIC => PRIMARY WEAPONS",
        TYPE_BANDAGES: "SETTINGS => TACTIC => BANDAGES",
        TYPE_INJURIES: "SETTINGS => TACTIC => INJURIES",
        TYPE_ENDURANCE: "SETTINGS => TACTIC => ENDURANCE",
        TYPE_REGENERATION: "SETTINGS => TACTIC => LIFE-REGENERATION",
        TYPE_RELOADING: "SETTINGS => TACTIC => LOSS OF AMMUNITION WHEN RELOADING",
        TYPE_NIGHTTIME_AMBIENCE: "SETTINGS => TACTIC => DARKEST NIGHT",
        TYPE_TEAMMATEABILITIES: "SETTINGS => TEAMMEMBERS => SPECIAL ABILITIES",
        TYPE_TEAMMATES_NUMBER: "LOBBY => NUMBER OF TEAMMEMBERS"
    }
    
    class AEnumRuleClass:
        # TYPES NUMERATION HAS TO GO FROM WEAKEST TO STRONGEST
        
        def __init__(self, rule: int, id_type: int):
            self.rule = rule
            self.id_type = id_type
        
        def copy(self):
            return TacticRule.AEnumRuleClass(
                self.rule,
                self.id_type
            )
        
        def __repr__(self):
            return f"[rule:{self.rule},id_type:{self.id_type}]"
    
    class PrimaryWeaponSlots(AEnumRuleClass):
        ONE = BEGINNER = LVL1 = 0
        TWO = ADVANCED = LVL2 = 1
        
        string_mode = {
            ONE: "ONE",
            TWO: "TWO"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_PRIMARYWEAPONSLOTS)
        
        def copy(self):
            return TacticRule.PrimaryWeaponSlots(
                self.rule
            )
    
    class Bandages(AEnumRuleClass):
        SMALL = BEGINNER = LVL1 = 0
        FEW = ROOKIE = LVL2 = 1
        MANY = ADVANCED = LVL3 = 2
        UNLIMITED = MASTER = LVL4 = 3
        
        string_mode = {
            SMALL: "SMALL",
            FEW: "FEW",
            MANY: "MANY",
            UNLIMITED: "UNLIMITED"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_BANDAGES)
        
        def copy(self):
            return TacticRule.Bandages(
                self.rule
            )

    class Injuries(AEnumRuleClass):
        ALWAYS = BEGINNER = LVL1 = 0
        OFTEN = ROOKIE = LVL2 = 1
        RARE = ADVANCED = LVL3 = 2
        NEVER = MASTER = LVL4 = 3
        
        string_mode = {
            ALWAYS: "ALWAYS",
            OFTEN: "OFTEN",
            RARE: "RARE",
            NEVER: "NEVER"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_INJURIES)
        
        def copy(self):
            return TacticRule.Injuries(
                self.rule
            )

    class Endurance(AEnumRuleClass):
        EXTREME = BEGINNER = LVL1 = 0
        NORMAL = ROOKIE = LVL2 = 1
        REDUCED = ADVANCED = LVL3 = 2
        NONE = MASTER = LVL4 = 3
        
        string_mode = {
            EXTREME: "EXTREME",
            NORMAL: "NORMAL",
            REDUCED: "REDUCED",
            NONE: "NONE"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_ENDURANCE)
        
        def copy(self):
            return TacticRule.Endurance(
                self.rule
            )

    class Regeneration(AEnumRuleClass):
        NEVER = BEGINNER = LVL1 = 0
        PARTIALLY = ROOKIE = LVL2 = 1
        ORIGINAL = ADVANCED = LVL3 = 2
        MAXIMAL = MASTER = LVL4 = 3
        
        string_mode = {
            NEVER: "NEVER",
            PARTIALLY: "PARTIALLY",
            ORIGINAL: "ORIGINAL",
            MAXIMAL: "MAXIMAL"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_REGENERATION)
        
        def copy(self):
            return TacticRule.Regeneration(
                self.rule
            )

    class Reloading(AEnumRuleClass):
        LOSS_ON_RELOAD = ON = LVL1 = 0
        SKILLED_RELOADER = OFF = LVL2 = 1
        
        string_mode = {
            LOSS_ON_RELOAD: "ON",
            SKILLED_RELOADER: "OFF"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_RELOADING)
        
        def copy(self):
            return TacticRule.Reloading(
                self.rule
            )

    class NighttimeAmbience(AEnumRuleClass):
        DARKEST_NIGHT = BEGINNER = LVL1 = 0
        BRIGHT_NIGHT = ADVANCED = LVL2 = 1
        
        string_mode = {
            DARKEST_NIGHT: "ON",
            BRIGHT_NIGHT: "OFF"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_NIGHTTIME_AMBIENCE)
        
        def copy(self):
            return TacticRule.NighttimeAmbience(
                self.rule
            )

    class TeammatesAbilities(AEnumRuleClass):
        OFF = BEGINNER = LVL1 = 0
        ON = ADVANCED = LVL2 = 1
        
        string_mode = {
            ON: "ON",
            OFF: "OFF"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_TEAMMATEABILITIES)
        
        def copy(self):
            return TacticRule.TeammatesAbilities(
                self.rule
            )
    
    class TeammatesNumber(AEnumRuleClass):
        NONE = BEGINNER = LVL1 = 0
        ONE = BEGINNER = LVL2 = 1
        TWO = ADVANCED = LVL3 = 2
        THREE = MASTER = LVL4 = 3
        
        string_mode = {
            NONE: "NONE",
            ONE: "ONE",
            TWO: "TWO",
            THREE: "THREE"
        }
        
        def __init__(self, rule):
            super().__init__(rule, TacticRule.TYPE_TEAMMATES_NUMBER)
        
        def copy(self):
            return TacticRule.TeammatesNumber(
                self.rule
            )
        
class InterfaceRule:
    NEVER = 0
    DYNAMIC = 1
    ALWAYS = 2
    NONE = 3
    ALL = 4
    SPECIFIC = 5
    DYNAMIC_LIGHT = 6
    
    string_modes = {
        NEVER: "NEVER",
        DYNAMIC: "DYNAMIC",
        ALWAYS: "ALWAYS",
        NONE: "NONE",
        ALL: "ALL",
        SPECIFIC: "SPECIFIC",
        DYNAMIC_LIGHT: "DYNAMIC -> LIGHT"
    }
    
    TYPE_COMBAT = 0
    TYPE_MISSION_REMINDER = 1
    TYPE_WARNINGS = 2
    TYPE_LOOT = 3
    TYPE_EXP = 4
    TYPE_MARKING = 5
    TYPE_MAP = 6
    TYPE_COOP_VIEW = 7
    TYPE_REMINDER_PLACE = 8
    
    settings_path_table = {
        TYPE_COMBAT: "SETTINGS => INTERFACE => CROSSHAIRS",
        TYPE_MISSION_REMINDER: "SETTINGS => INTERFACE => MISSION REMINDER",
        TYPE_WARNINGS: "SETTINGS => INTERFACE => DETECTION AND WARNING",
        TYPE_LOOT: "SETTINGS => INTERFACE => LOOT MARKING AND SHADER / LOOT NOTICE",
        TYPE_EXP: "SETTINGS => INTERFACE => EXP MODULE",
        TYPE_MARKING: "SETTINGS => INTERFACE => HUD MARKING",
        TYPE_MAP: "SETTINGS => INTERFACE => MAPS",
        TYPE_COOP_VIEW: "SETTINGS => INTERFACE => KOOP AND SYNC SHOTS",
        TYPE_REMINDER_PLACE: "SETTINGS => INTERFACE => REMINDER AND PLACE"
    }
    
    SETTING_CROSSHAIR = 0
    SETTING_HITMARKER = 1
    SETTING_ENDURANCE = 2
    SETTING_WEAPON_OBJECT_VIEW = 3
    SETTING_GADGED_INFORMATION = 4
    SETTING_CLASS_TECHNIQUE = 5
    SETTING_REMINDER = 6
    SETTING_DETECTION_VIEW = 7
    SETTING_WARNINGS = 8
    SETTING_MARKING = 9
    SETTING_SHADER = 10
    SETTING_NOTIFICATION = 11
    SETTING_EXP_MODULE = 12
    SETTING_ENEMIES = 13
    SETTING_ALLIES = 14
    SETTING_TEAMMATES = 15
    SETTING_OBJECTION_GOALS = 16
    SETTING_COMMUNICATION = 17
    SETTING_ALARM_SYMBOL = 18
    SETTING_PLACES = 19
    SETTING_MINIMAP = 20
    SETTING_MINIMAP_PULSE_CLOUD = 21
    SETTING_MINIMAP_ENEMY_SYMBOL = 22
    SETTING_MINIMAP_ALLIES_SYMBOL = 23
    SETTING_COOP_MODULE = 24
    SETTING_CURRENT_PLACE = 25
    
    string_settings = {
        SETTING_CROSSHAIR: "CROSSHAIR",
        SETTING_HITMARKER: "HITMARKER",
        SETTING_ENDURANCE: "ENDURANCE",
        SETTING_WEAPON_OBJECT_VIEW: "WEAPON OBJECT VIEW",
        SETTING_GADGED_INFORMATION: "GADGED INFORMATION",
        SETTING_CLASS_TECHNIQUE: "CLASS TECHNIQUE",
        SETTING_REMINDER: "REMINDER",
        SETTING_DETECTION_VIEW: "DETECTION VIEW",
        SETTING_WARNINGS: "WARNINGS",
        SETTING_MARKING: "MARKING",
        SETTING_SHADER: "SHADER",
        SETTING_NOTIFICATION: "NOTIFICATION",
        SETTING_EXP_MODULE: "EXP MODULE",
        SETTING_ENEMIES: "ENEMIES",
        SETTING_ALLIES: "ALLIES",
        SETTING_TEAMMATES: "TEAMMATES",
        SETTING_OBJECTION_GOALS: "OBJECTION GOALS",
        SETTING_COMMUNICATION: "COMMUNICATION",
        SETTING_ALARM_SYMBOL: "ALARM SYMBOL",
        SETTING_PLACES: "PLACES",
        SETTING_MINIMAP: "MINIMAP",
        SETTING_MINIMAP_PULSE_CLOUD: "MINIMAP PULSE CLOUD",
        SETTING_MINIMAP_ENEMY_SYMBOL: "MINIMAP ENEMY SYMBOL",
        SETTING_MINIMAP_ALLIES_SYMBOL: "MINIMAP ALLIES SYMBOL",
        SETTING_COOP_MODULE: "COOP MODULE",
        SETTING_CURRENT_PLACE: "CURRENT PLACE"
    }
    
    class SettingRule:
        def __init__(self, id_type: int):
            self.id_type = id_type
        
        def copy(self):
            return InterfaceRule.SettingRule(self.id_type)
        
        def __repr__(self):
            return f"""[id_type:{self.id_type}]"""
    
    class Combat(SettingRule):
        def __init__(self,
                    crosshair: int,
                    hitMarker: int,
                    endurcance: int,
                    weapon_object_view: int,
                    gadged_information: int,
                    class_technique: int,
                    ):
            super().__init__(InterfaceRule.TYPE_COMBAT)
            self.crosshair = crosshair
            self.hitmarker = hitMarker
            self.endurance = endurcance
            self.weapon_object_view = weapon_object_view
            self.gadged_information = gadged_information
            self.class_technque = class_technique
        
        def copy(self):
            return InterfaceRule.Combat(
                self.crosshair,
                self.hitmarker,
                self.endurance,
                self.weapon_object_view,
                self.gadged_information,
                self.class_technque
            )
    
    class MissionReminder(SettingRule):
        def __init__(self,
                    reminder: int):
            super().__init__(InterfaceRule.TYPE_MISSION_REMINDER)
            self.reminder = reminder
        
        def copy(self):
            return InterfaceRule.MissionReminder(
                self.reminder
            )
    
    class Warnings(SettingRule):
        def __init__(self,
                    detection_view: int,
                    warnings: int):
            super().__init__(InterfaceRule.TYPE_WARNINGS)
            self.detection_view = detection_view
            self.warnings = warnings
        
        def copy(self):
            return InterfaceRule.Warnings(
                self.detection_view,
                self.warnings
            )
    
    class Loot(SettingRule):
        def __init__(self,
                    marking: int,
                    shader: int,
                    notifictaion: int):
            super().__init__(InterfaceRule.TYPE_LOOT)
            self.marking = marking
            self.shader = shader
            self.notification = notifictaion
        
        def copy(self):
            return InterfaceRule.Loot(
                self.marking,
                self.shader,
                self.notification
            )

    class Exp(SettingRule):
        def __init__(self,
                    exp_module: int):
            super().__init__(InterfaceRule.TYPE_EXP)
            self.exp_module = exp_module
        
        def copy(self):
            return InterfaceRule.Exp(
                self.exp_module
            )
    
    class Marking(SettingRule):
        def __init__(self,
                    enemies: int,
                    allies: int,
                    teammates: int,
                    objection_goals: int,
                    communication: int,
                    alarm_symbol: int,
                    places: int):
            super().__init__(InterfaceRule.TYPE_MARKING)
            self.enemies = enemies
            self.allies = allies
            self.teammates = teammates
            self.objection_goals = objection_goals
            self.communication = communication
            self.alarm_symbol = alarm_symbol
            self.places = places
        
        def copy(self):
            return InterfaceRule.Marking(
                self.enemies,
                self.allies,
                self.teammates,
                self.objection_goals,
                self.communication,
                self.alarm_symbol,
                self.places
            )
    
    class Map(SettingRule):
        def __init__(self,
                    minimap: int,
                    minimap_pulse_cloud: int,
                    minimap_enemy_symbol: int,
                    minimap_allies_symbol: int,
                    ):
            super().__init__(InterfaceRule.TYPE_MAP)
            self.minimap = minimap
            self.minimap_pulse_cloud = minimap_pulse_cloud
            self.minimap_enemy_symbol = minimap_enemy_symbol
            self.minimap_allies_symbol = minimap_allies_symbol
        
        def copy(self):
            return InterfaceRule.Map(
                self.minimap,
                self.minimap_pulse_cloud,
                self.minimap_enemy_symbol,
                self.minimap_allies_symbol
            )
    
    class CoopView(SettingRule):
        def __init__(self,
                    coop_module: int):
            super().__init__(InterfaceRule.TYPE_COOP_VIEW)
            self.coop_module = coop_module
        
        def copy(self):
            return InterfaceRule.CoopView(
                self.coop_module
            )
    
    class ReminderPlace(SettingRule):
        def __init__(self,
                    current_place: int):
            super().__init__(InterfaceRule.TYPE_REMINDER_PLACE)
            self.current_place = current_place
        
        def copy(self):
            return InterfaceRule.ReminderPlace(
                self.current_place
            )

class RuleWorlparameters:
    def __init__(self,
                 enemy_drones_are_present: bool,
                 azrael_patrouls_are_active: bool,
                 helicopter_patrouls_are_active: bool,
                 operation_amber_sky_is_active: bool
                 ):
        self.enemy_drones_are_present = enemy_drones_are_present
        self.azrael_patrouls_are_active = azrael_patrouls_are_active
        self.helicopter_patrouls_are_active = helicopter_patrouls_are_active
        self.operation_amber_sky_is_active = operation_amber_sky_is_active
    
    def clear(self):
        self.enemy_drones_are_present = False
        self.azrael_patrouls_are_active = False
        self.helicopter_patrouls_are_active = False
        self.operation_amber_sky_is_active = False

class RuleGeneral(IOLoaderClass):
    KEY_NAME_NUMLOCK = KEY_NAME_DISABLING = "NumLock"
    KEY_NAME_USER_SPECIFIED = KEY_NAME_ENABLED = "<Key is enabled | user specified>"

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    boolean_string_table_keystates = {
        False: KEY_NAME_DISABLING,
        True: KEY_NAME_ENABLED
    }
    
    boolean_string_table_switchstates = {
        False: INACTIVE,
        True: ACTIVE
    }

    SETTING_CAN_USE_DRONE = 0
    SETTING_CAN_USE_NIGHTVISION = 1
    SETTING_CAN_OPEN_MAP = 2
    SETTING_CAN_USE_OPTICAL_CAMOUFLAGE = 3
    SETTING_CAN_GRAB_ENEMIES = 4
    SETTING_CAN_USE_CLOSE_COMBAT = 5
    SETTING_CAN_USE_CLASS_TECHNIQUE = 6
    SETTING_CAN_MARK_SYNCSHOT = 7

    SETTING_ENEMY_DRONES_ARE_PRESENT = 8
    SETTING_AZRAEL_PATROULS_ARE_ACTIVE = 9
    SETTING_HELICOPTER_PATROULS_ARE_ACTIVE = 10
    SETTING_OPERATION_AMBER_SKY_IS_ACTIVE = 11
    
    string_setting_paths = {
        SETTING_CAN_USE_DRONE: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => DRONE => USE DRONE",
        SETTING_CAN_USE_NIGHTVISION: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => CHANGE SIGHTMODE",
        SETTING_CAN_OPEN_MAP: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => PLAYER => OPEN TACTICAL MAP",
        SETTING_CAN_USE_OPTICAL_CAMOUFLAGE: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => OPTICAL CAMOUFLAGE",
        SETTING_CAN_GRAB_ENEMIES: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => GRAB ENEMIES",
        SETTING_CAN_USE_CLOSE_COMBAT: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => CLOSE COMBAT",
        SETTING_CAN_USE_CLASS_TECHNIQUE: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => CLASS TECHNIQUE",
        SETTING_CAN_MARK_SYNCSHOT: "SETTINGS => KEYBOARD AND MOUSE => CHANGE CONTROL => COMBAT AND TROOP => PING / MARK FOR SYNCSHOT",
        
        SETTING_ENEMY_DRONES_ARE_PRESENT: "WORLD PARAMETERS => ENEMY DRONES",
        SETTING_AZRAEL_PATROULS_ARE_ACTIVE: "WORLD PARAMETERS => AZRAEL DRONES",
        SETTING_HELICOPTER_PATROULS_ARE_ACTIVE: "WORLD PARAMETERS => HELICOPTER PATROULS",
        SETTING_OPERATION_AMBER_SKY_IS_ACTIVE: "WORLD PARAMETERS => AMBER SKY"
    }
    
    def setting_is_non_key(setting: int):
        non_key_settings = [
            RuleGeneral.SETTING_ENEMY_DRONES_ARE_PRESENT,
            RuleGeneral.SETTING_AZRAEL_PATROULS_ARE_ACTIVE,
            RuleGeneral.SETTING_HELICOPTER_PATROULS_ARE_ACTIVE,
            RuleGeneral.SETTING_OPERATION_AMBER_SKY_IS_ACTIVE
        ]
        return setting in non_key_settings
    
    def __init__(self,
                drone: bool = False,
                nightvision: bool = False,
                map_open: bool = False,
                optical_camouflage: bool = False,
                can_grab_enemies: bool = False,
                close_combat: bool = False,
                class_technique: bool = False,
                can_syncshot: bool = False,
                enemy_drones_are_present: bool = False,
                azrael_patrouls_are_active: bool = False,
                helicopter_patrouls_are_active: bool = False,
                operation_amber_sky_is_active: bool = False
                ):
        self.can_use_drone = drone
        self.can_use_nightvision = nightvision
        self.can_open_map = map_open
        self.can_use_optical_camouflage = optical_camouflage
        self.can_grab_enemies = can_grab_enemies
        self.can_use_close_combat = close_combat
        self.can_use_class_technique = class_technique
        self.can_mark_syncshot = can_syncshot
        self.worlparams = RuleWorlparameters(
            enemy_drones_are_present,
            azrael_patrouls_are_active,
            helicopter_patrouls_are_active,
            operation_amber_sky_is_active
        )
    
    def set_vars_dict(self, data):
        pass

    def __dict__(self):
        pass
    
    def clear(self):
        self.can_use_drone = False
        self.can_use_nightvision = False
        self.can_open_map = False
        self.can_use_optical_camouflage = False
        self.can_grab_enemies = False
        self.can_mark_syncshot = False
        self.can_use_close_combat = False
        self.can_use_class_technique = False
        self.worlparams.clear()
    
    def copy(self):
        return RuleGeneral(
            self.can_use_drone,
            self.can_use_nightvision,
            self.can_open_map,
            self.can_use_optical_camouflage,
            self.can_grab_enemies,
            self.can_use_close_combat,
            self.can_use_class_technique,
            self.can_mark_syncshot,
            self.worlparams.enemy_drones_are_present,
            self.worlparams.azrael_patrouls_are_active,
            self.worlparams.helicopter_patrouls_are_active,
            self.worlparams.operation_amber_sky_is_active
        )
    
    def __repr__(self):
        return f"""
            can_use_drone={self.can_use_drone},
            can_use_nightvision={self.can_use_nightvision},
            can_open_map={self.can_open_map},
            can_use_optical_camouflage={self.can_use_optical_camouflage},
            can_grab_enemies={self.can_grab_enemies},
            can_use_close_combat={self.can_use_close_combat},
            can_use_class_technique={self.can_use_class_technique}
            can_syncshot={self.can_mark_syncshot},
            enemy_drones_are_present={self.worlparams.enemy_drones_are_present}
            azrael_patrouls_are_active={self.worlparams.azrael_patrouls_are_active}
            helicopter_patrouls_are_active={self.worlparams.helicopter_patrouls_are_active}
            operation_amber_sky_is_active={self.worlparams.operation_amber_sky_is_active}"""