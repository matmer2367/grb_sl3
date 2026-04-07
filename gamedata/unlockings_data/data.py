from typing import List

from utils import IOLoaderClass

from ..utils import character
from ..bcolors import bcolors
from ..utils import rules

class CosmeticsData(IOLoaderClass):
    TYPE_OPERATOR = 0
    TYPE_HAIR = 1
    TYPE_HAIR_COLOR = 2
    TYPE_EYE_COLOR = 3
    TYPE_BEARD = 4
    TYPE_CLOTHING_COLOR = 5
    TYPE_HEAD = 6
    TYPE_VEST = 7
    TYPE_HANDS = 8
    TYPE_PANTS = 9
    TYPE_BOOTS = 10
    TYPE_HEADSET = 11
    TYPE_GLASSES = 12
    TYPE_BACKPACK = 13
    TYPE_TOP = 14
    TYPE_MASK = 15
    TYPE_PATCH = 16
    TYPE_NIGHTGOGGLES = 17
    TYPE_KNIFE = 18
    TYPE_FACE_DRAWING = 19
    TYPE_FACE_DETAILS = 20
    
    def __init__(self):
        self.operator: int = 0
        self.hair: int = 0
        self.hair_color: int = 0
        self.eye_color: int = 0
        self.beard: int = 0
        self.clothing_color: int = 0
        self.head: int = 0
        self.vest: int = 0
        self.hands: int = 0
        self.pants: int = 0
        self.boots: int = 0
        self.headset: int = 0
        self.glasses: int = 0
        self.backpack: int = 0
        self.top: int = 0
        self.mask: int = 0
        self.patch: int = 0
        self.nightgoggles: int = 0
        self.knife: int = 0
        self.face_drawing: int = 0
        self.face_details: int = 0
    
    def set_vars_dict(self, data):
        self.operator = data["operator"]
        self.hair = data["hair"]
        self.hair_color = data["hair_color"]
        self.eye_color = data["eye_color"]
        self.beard = data["beard"]
        self.clothing_color = data["clothing_color"]
        self.head = data["head"]
        self.vest = data["vest"]
        self.hands = data["hands"]
        self.pants = data["pants"]
        self.boots = data["boots"]
        self.headset = data["headset"]
        self.glasses = data["glasses"]
        self.backpack = data["backpack"]
        self.top = data["top"]
        self.mask = data["mask"]
        self.patch = data["patch"]
        self.nightgoggles = data["nightgoggles"]
        self.knife = data["knife"]
        self.face_drawing = data["face_drawing"]
        self.face_details = data["face_details"]
    
    def __dict__(self):
        data = [
            ("operator", self.operator),
            ("hair", self.hair),
            ("hair_color", self.hair_color),
            ("eye_color", self.eye_color),
            ("beard", self.beard),
            ("clothing_color", self.clothing_color),
            ("head", self.head),
            ("vest", self.vest),
            ("hands", self.hands),
            ("pants", self.pants),
            ("boots", self.boots),
            ("headset", self.headset),
            ("glasses", self.glasses),
            ("backpack", self.backpack),
            ("top", self.top),
            ("mask", self.mask),
            ("patch", self.patch),
            ("nightgoggles", self.nightgoggles),
            ("knife", self.knife),
            ("face_drawing", self.face_drawing),
            ("face_details", self.face_details)
        ]
        
        res = {}
        for d in data:
            res[d[0]] = d[1]
        return res
    
    def get_string(self, type: int):
        if type == self.TYPE_OPERATOR:
            return character.operator_string_names[self.operator]
        if type == self.TYPE_HAIR:
            return character.hair_string_names[self.hair]
        if type == self.TYPE_HAIR_COLOR:
            return character.hair_color_string_names[self.hair_color]
        if type == self.TYPE_EYE_COLOR:
            return character.eyecolor_string_names[self.eye_color]
        if type == self.TYPE_BEARD:
            return character.beard_string_names[self.beard]
        if type == self.TYPE_CLOTHING_COLOR:
            return character.clothingcolor_string_names[self.clothing_color]
        if type == self.TYPE_HEAD:
            return character.head_string_names[self.head]
        if type == self.TYPE_VEST:
            return character.vest_string_names[self.vest]
        if type == self.TYPE_HANDS:
            return character.hands_string_names[self.hands]
        if type == self.TYPE_PANTS:
            return character.pants_string_names[self.pants]
        if type == self.TYPE_BOOTS:
            return character.boots_string_names[self.boots]
        if type == self.TYPE_HEADSET:
            return character.headset_string_names[self.headset]
        if type == self.TYPE_GLASSES:
            return character.glasses_string_names[self.glasses]
        if type == self.TYPE_BACKPACK:
            return character.backpack_string_names[self.backpack]
        if type == self.TYPE_TOP:
            return character.top_string_names[self.top]
        if type == self.TYPE_MASK:
            return character.mask_string_names[self.mask]
        if type == self.TYPE_PATCH:
            return character.patch_string_names[self.patch]
        if type == self.TYPE_NIGHTGOGGLES:
            return character.nightgoggles_string_names[self.nightgoggles]
        if type == self.TYPE_KNIFE:
            return character.knife_string_names[self.knife]
        if type == self.TYPE_FACE_DRAWING:
            return character.face_drawing_string_names[self.face_drawing]
        if type == self.TYPE_FACE_DETAILS:
            return character.face_details_string_names[self.face_details]
        
    
    def clear(self):
        self.operator: int = 0
        self.hair: int = 0
        self.hair_color: int = 0
        self.eye_color: int = 0
        self.beard: int = 0
        self.clothing_color: int = 0
        self.head: int = 0
        self.vest: int = 0
        self.hands: int = 0
        self.pants: int = 0
        self.boots: int = 0
        self.headset: int = 0
        self.glasses: int = 0
        self.backpack: int = 0
        self.top: int = 0
        self.mask: int = 0
        self.patch: int = 0
        self.nightgoggles: int = 0
        self.knife: int = 0
        self.face_drawing: int = 0
        self.face_details: int = 0
    
    def copy(self):
        copy_var = CosmeticsData()
        copy_var.operator = self.operator
        copy_var.hair = self.hair
        copy_var.hair_color = self.hair_color
        copy_var.eye_color = self.eye_color
        copy_var.beard = self.beard
        copy_var.clothing_color = self.clothing_color
        copy_var.head = self.head
        copy_var.vest = self.vest
        copy_var.hands = self.hands
        copy_var.pants = self.pants
        copy_var.boots = self.boots
        copy_var.headset = self.headset
        copy_var.glasses = self.glasses
        copy_var.backpack = self.backpack
        copy_var.top = self.top
        copy_var.mask = self.mask
        copy_var.patch = self.patch
        copy_var.nightgoggles = self.nightgoggles
        copy_var.knife = self.knife
        copy_var.face_drawing = self.face_drawing
        copy_var.face_details = self.face_details
        return copy_var
    
    def __repr__(self):
        return f"""
            operator={self.operator},
            hair={self.hair},
            hair_color={self.hair_color},
            eye_color={self.eye_color},
            beard={self.beard},
            clothing_color={self.clothing_color},
            head={self.head},
            vest={self.vest},
            hands={self.hands},
            pants={self.pants},
            boots={self.boots},
            headset={self.headset},
            glasses={self.glasses},
            backpack={self.backpack},
            top={self.top},
            mask={self.mask},
            patch={self.patch},
            nightgoggles={self.nightgoggles},
            knife={self.knife}
            face_drawing={self.face_drawing}
            face_details={self.face_details}"""
        
class WeaponRulesData(IOLoaderClass):
    def __init__(self):
        self.hfw: rules.ArmoryRule.WeaponRule = None
        self.stg: rules.ArmoryRule.WeaponRule = None
        self.psg: rules.ArmoryRule.WeaponRule = None
        self.lmg: rules.ArmoryRule.WeaponRule = None
        self.mp: rules.ArmoryRule.WeaponRule = None
        self.ssg: rules.ArmoryRule.WeaponRule = None
        self.sf: rules.ArmoryRule.WeaponRule = None
    
    def clear(self):
        self.hfw: rules.ArmoryRule.WeaponRule = None
        self.stg: rules.ArmoryRule.WeaponRule = None
        self.psg: rules.ArmoryRule.WeaponRule = None
        self.lmg: rules.ArmoryRule.WeaponRule = None
        self.mp: rules.ArmoryRule.WeaponRule = None
        self.ssg: rules.ArmoryRule.WeaponRule = None
        self.sf: rules.ArmoryRule.WeaponRule = None
    
    def copy(self):
        copy_var = WeaponRulesData()
        copy_var.hfw = self.hfw.copy()
        copy_var.stg = self.stg.copy()
        copy_var.psg = self.psg.copy()
        copy_var.lmg = self.lmg.copy()
        copy_var.mp = self.mp.copy()
        copy_var.ssg = self.ssg.copy()
        copy_var.sf = self.sf.copy()
        return copy_var
    
    def __repr__(self):
        return f"""
            hfw={self.hfw},
            stg={self.stg},
            psg={self.psg},
            lmg={self.lmg},
            mp={self.mp},
            ssg={self.ssg},
            sf={self.sf}"""
        
class TacticalSettingData(IOLoaderClass):
    def __init__(self):
        self.bandages: rules.TacticRule.Bandages = None
        self.endurance: rules.TacticRule.Endurance = None
        self.injuries: rules.TacticRule.Injuries = None
        self.nighttime_ambience: rules.TacticRule.NighttimeAmbience = None
        self.primary_weapon_slots: rules.TacticRule.PrimaryWeaponSlots = None
        self.regeneration: rules.TacticRule.Regeneration = None
        self.reloading: rules.TacticRule.Reloading = None
        self.teammates_abilities: rules.TacticRule.TeammatesAbilities = None
        self.teammates_number: rules.TacticRule.TeammatesNumber = None
    
    def set_vars_dict(self, data):
        pass

    def __dict__(self):
        pass
    
    def clear(self):
        self.bandages: rules.TacticRule.Bandages = None
        self.endurance: rules.TacticRule.Endurance = None
        self.injuries: rules.TacticRule.Injuries = None
        self.nighttime_ambience: rules.TacticRule.NighttimeAmbience = None
        self.primary_weapon_slots: rules.TacticRule.PrimaryWeaponSlots = None
        self.regeneration: rules.TacticRule.Regeneration = None
        self.reloading: rules.TacticRule.Reloading = None
        self.teammates_abilities: rules.TacticRule.TeammatesAbilities = None
        self.teammates_number: rules.TacticRule.TeammatesNumber = None

    def copy(self):
        copy_val = TacticalSettingData()
        copy_val.bandages = self.bandages.copy()
        copy_val.endurance = self.endurance.copy()
        copy_val.injuries = self.injuries.copy()
        copy_val.nighttime_ambience = self.nighttime_ambience.copy()
        copy_val.primary_weapon_slots = self.primary_weapon_slots.copy()
        copy_val.regeneration = self.regeneration.copy()
        copy_val.reloading = self.reloading.copy()
        copy_val.teammates_abilities = self.teammates_abilities.copy()
        copy_val.teammates_number = self.teammates_number.copy()
        return copy_val
    
    def __repr__(self):
        return f"""
            bandages= {self.bandages},
            endurance= {self.endurance},
            injuries= {self.injuries},
            nighttime_ambience= {self.nighttime_ambience},
            primary_weapon_slots= {self.primary_weapon_slots},
            regeneration= {self.regeneration},
            reloading= {self.reloading},
            teammates_abilities= {self.teammates_abilities},
            teammates_number= {self.teammates_number}"""
        
class InterfaceSettingData(IOLoaderClass):
    def __init__(self):
        self.combat: rules.InterfaceRule.Combat = None
        self.mission_reminder: rules.InterfaceRule.MissionReminder = None
        self.warnings: rules.InterfaceRule.Warnings = None
        self.loot: rules.InterfaceRule.Loot = None
        self.exp: rules.InterfaceRule.Exp = None
        self.marking: rules.InterfaceRule.Marking = None
        self.map: rules.InterfaceRule.Map = None
        self.coop_view: rules.InterfaceRule.CoopView = None
        self.reminder_place: rules.InterfaceRule.ReminderPlace = None
    
    def set_vars_dict(self, data):
        pass

    def __dict__(self):
        pass
    
    def clear(self):
        self.combat: rules.InterfaceRule.Combat = None
        self.mission_reminder: rules.InterfaceRule.MissionReminder = None
        self.warnings: rules.InterfaceRule.Warnings = None
        self.loot: rules.InterfaceRule.Loot = None
        self.exp: rules.InterfaceRule.Exp = None
        self.marking: rules.InterfaceRule.Marking = None
        self.map: rules.InterfaceRule.Map = None
        self.coop_view: rules.InterfaceRule.CoopView = None
        self.reminder_place: rules.InterfaceRule.ReminderPlace = None
    
    def copy(self):
        copy_val = InterfaceSettingData()
        copy_val.combat = self.combat.copy()
        copy_val.mission_reminder = self.mission_reminder.copy()
        copy_val.warnings = self.warnings.copy()
        copy_val.loot = self.loot.copy()
        copy_val.exp = self.exp.copy()
        copy_val.marking = self.marking.copy()
        copy_val.map = self.map.copy()
        copy_val.coop_view = self.coop_view.copy()
        copy_val.reminder_place = self.reminder_place.copy()
        return copy_val
    
    def __repr__(self):
        return f"""
            combat= {self.combat},
            mission_reminder= {self.mission_reminder},
            warnings= {self.warnings},
            loot= {self.loot},
            exp= {self.exp},
            marking= {self.marking},
            map= {self.map},
            coop_view= {self.coop_view},
            reminder_place= {self.reminder_place}"""

class UnlockingsAndAssignedData(IOLoaderClass):
    def __init__(self):
        self.cosmetics: CosmeticsData = CosmeticsData()
        self.allowed_weapons: List[int] = []
        self.weapon_rules: WeaponRulesData = WeaponRulesData()
        self.tactical_settings: TacticalSettingData = TacticalSettingData()
        self.interface_settings: InterfaceSettingData = InterfaceSettingData()
        self.general_rules: rules.RuleGeneral = rules.RuleGeneral(False, False, False, False, False, False, False, False, False, False, False, False)
    
    def set_vars_dict(self, data):
        self.cosmetics.set_vars_dict(data["cosmetics"])
        self.allowed_weapons = data["allowed_weapons"]
        self.tactical_settings.set_vars_dict(data["tactical_settings"])
        self.interface_settings.set_vars_dict(data["interface_settings"])
        self.general_rules.set_vars_dict(data["general_rules"])
        
    def __dict__(self):
        return {
            "cosmetics": self.cosmetics.__dict__(),
            "allowed_weapons": self.allowed_weapons.copy(),
            "tactical_settings": self.tactical_settings.__dict__(),
            "interface_settings": self.interface_settings.__dict__(),
            "general_rules": self.general_rules.__dict__()
        }
    
    def clear(self):
        self.cosmetics.clear()
        self.allowed_weapons.clear()
        self.weapon_rules.clear()
        self.tactical_settings.clear()
        self.interface_settings.clear()
        self.general_rules.clear()
    
    def copy(self):
        copy_var = UnlockingsAndAssignedData()
        copy_var.cosmetics = self.cosmetics.copy()
        copy_var.allowed_weapons = self.allowed_weapons.copy()
        copy_var.weapon_rules = self.weapon_rules.copy()
        copy_var.tactical_settings = self.tactical_settings.copy()
        copy_var.interface_settings = self.interface_settings.copy()
        copy_var.general_rules = self.general_rules.copy()
        return copy_var
    
    def __repr__(self):
        return f"{bcolors.CYAN}UnlockingsAndAssignedData{bcolors.PURPLE}({bcolors.ENDC}\n\t{bcolors.YELLOW}cosmetics{bcolors.ENDC}={self.cosmetics},\n\t{bcolors.YELLOW}allowed_weapons{bcolors.ENDC}={self.allowed_weapons},\n\t{bcolors.YELLOW}weapon_rules{bcolors.ENDC}={self.weapon_rules},\n\t{bcolors.YELLOW}tactical_settings{bcolors.ENDC}={self.tactical_settings},\n\t{bcolors.YELLOW}interface_settings{bcolors.ENDC}={self.interface_settings},\n\t{bcolors.YELLOW}general_rules{bcolors.ENDC}={self.general_rules}\n{bcolors.PURPLE}){bcolors.ENDC}"
