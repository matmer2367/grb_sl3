from .unlockings_data.data import UnlockingsAndAssignedData
from .comparision_results import CosmeticsComparisionResult, AllowedWeaponsComparisionResult, WeaponRuleComparisionResult, TacticalSettingsComparisionResult, InterfaceSettingComparisionResult, GeneralRulesComparisionResult, RuleComparisonResult
from .utils import character, rules

from typing import List

class ComparisionResult:
    def __init__(self,
                 cosmetics: List[CosmeticsComparisionResult],
                 allowed_weapons: List[AllowedWeaponsComparisionResult],
                 weapon_rules: List[WeaponRuleComparisionResult],
                 tactical_settings: List[TacticalSettingsComparisionResult],
                 interface_settings: List[InterfaceSettingComparisionResult],
                 general_rules: List[GeneralRulesComparisionResult]):
        self.cosmetics = cosmetics
        self.allowed_weapons = allowed_weapons
        self.weapon_rules = weapon_rules
        self.tactical_settings = tactical_settings
        self.interface_settings = interface_settings
        self.general_rules = general_rules

class UnlockingsAndAssignedDataComparer:
    class WeaponOpticsComparisionResult:
        def __init__(self, new_optics: List[int], rem_optics: List[int]):
            self.new_optics = new_optics
            self.rem_optics = rem_optics
    
    def __init__(self, before: UnlockingsAndAssignedData = None, after: UnlockingsAndAssignedData = None):
        self.before = before
        self.after = after
    
    def set_before(self, data: UnlockingsAndAssignedData):
        self.before = data
    
    def set_after(self, data: UnlockingsAndAssignedData):
        self.after = data

    def compare_cosmetics(self) -> List[CosmeticsComparisionResult]:
        bef_cos = self.before.cosmetics
        after_cos = self.after.cosmetics
        res = []
        
        if bef_cos.operator != after_cos.operator:
            res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.operator_string_names[after_cos.operator], "OPERATOR"))
        if bef_cos.hair != after_cos.hair:
            res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.hair_string_names[after_cos.hair], "HAIR"))
        if bef_cos.hair_color != after_cos.hair_color:
            res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.hair_color_string_names[after_cos.hair_color], "HAIR COLOR"))
        if bef_cos.eye_color != after_cos.eye_color:
            res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.eyecolor_string_names[after_cos.eye_color], "EYE COLOR"))
        if bef_cos.beard != after_cos.beard:
            if after_cos.beard == character.Beard.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.beard_string_names[after_cos.beard], "BEARD"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.beard_string_names[after_cos.beard], "BEARD"))
        if bef_cos.clothing_color != after_cos.clothing_color:
            res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.clothingcolor_string_names[after_cos.clothing_color], "CLOTHING COLOR"))
        if bef_cos.head != after_cos.head:
            if after_cos.head == character.Head.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.head_string_names[after_cos.head], "HEAD"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.head_string_names[after_cos.head], "HEAD"))
        if bef_cos.vest != after_cos.vest:
            if after_cos.vest == character.Vest.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.vest_string_names[after_cos.vest], "VEST"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.vest_string_names[after_cos.vest], "VEST"))
        if bef_cos.hands != after_cos.hands:
            if after_cos.hands == character.Hands.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.hands_string_names[after_cos.hands], "HANDS"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.hands_string_names[after_cos.hands], "HANDS"))
        if bef_cos.pants != after_cos.pants:
            if bef_cos.pants < after_cos.pants:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.pants_string_names[after_cos.pants], "PANTS"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.pants_string_names[after_cos.pants], "PANTS"))
        if bef_cos.boots != after_cos.boots:
            if bef_cos.boots < after_cos.boots:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.boots_string_names[after_cos.boots], "BOOTS"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.boots_string_names[after_cos.boots], "BOOTS"))
        if bef_cos.headset != after_cos.headset:
            if after_cos.headset == character.Headset.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.headset_string_names[after_cos.headset], "HEADSET"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.headset_string_names[after_cos.headset], "HEADSET"))
        if bef_cos.glasses != after_cos.glasses:
            if after_cos.glasses == character.Glasses.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.glasses_string_names[after_cos.glasses], "GLASSES"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.glasses_string_names[after_cos.glasses], "GLASSES"))
        if bef_cos.backpack != after_cos.backpack:
            if after_cos.backpack == character.Backpack.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.backpack_string_names[after_cos.backpack], "BACKPACK"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.backpack_string_names[after_cos.backpack], "BACKPACK"))
        if bef_cos.top != after_cos.top:
            if bef_cos.top < after_cos.top:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.top_string_names[after_cos.top], "TOP"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.top_string_names[after_cos.top], "TOP"))
        if bef_cos.mask != after_cos.mask:
            if after_cos.mask == character.Mask.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.mask_string_names[after_cos.mask], "MASK"))
            elif bef_cos.mask < after_cos.mask:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.mask_string_names[after_cos.mask], "MASK"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.mask_string_names[after_cos.mask], "MASK"))
        if bef_cos.patch != after_cos.patch:
            if after_cos.patch == character.Patch.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.patch_string_names[after_cos.patch], "PATCH"))
            elif bef_cos.patch < after_cos.patch:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.patch_string_names[after_cos.patch], "PATCH"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.patch_string_names[after_cos.patch], "PATCH"))
        if bef_cos.nightgoggles != after_cos.nightgoggles:
            if after_cos.nightgoggles == character.Nightgoggles.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.nightgoggles_string_names[after_cos.nightgoggles], "NIGHTGOGGLES"))
            elif bef_cos.nightgoggles < after_cos.nightgoggles:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.nightgoggles_string_names[after_cos.nightgoggles], "NIGHTGOGGLES"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.nightgoggles_string_names[after_cos.nightgoggles], "NIGHTGOGGLES"))
        if bef_cos.knife != after_cos.knife:
            if after_cos.knife == character.Knife.SIMPLE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.knife_string_names[after_cos.knife], "KNIFE"))
            elif bef_cos.knife < after_cos.knife:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, character.knife_string_names[after_cos.knife], "KNIFE"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, character.knife_string_names[after_cos.knife], "KNIFE"))
        
        if bef_cos.face_drawing != after_cos.face_drawing:
            if after_cos.face_drawing == character.FaceDrawing.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.face_drawing_string_names[after_cos.face_drawing], "FACE DRAWING"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.face_drawing_string_names[after_cos.face_drawing], "FACE DRAWING"))
        
        if bef_cos.face_details != after_cos.face_details:
            if after_cos.face_details == character.FaceDetails.NONE:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, character.face_details_string_names[after_cos.face_details], "FACE DETAILS"))
            else:
                res.append(CosmeticsComparisionResult(RuleComparisonResult.MODE_IS_CHANGED, character.face_details_string_names[after_cos.face_details], "FACE DETAILS"))
        
        return res

    def compare_allowed_weapons(self) -> List[AllowedWeaponsComparisionResult]:
        bef_aw = self.before.allowed_weapons
        after_aw = self.after.allowed_weapons
        new_wt = []
        rem_wt = []
        res = []
        
        #new weapons
        for wt in after_aw:
            if wt not in bef_aw:
                new_wt.append(wt)
        
        #removed weapons
        for wt in bef_aw:
            if wt not in after_aw:
                rem_wt.append(wt)
        
        if new_wt.__len__() > 0:
            res.append(AllowedWeaponsComparisionResult(RuleComparisonResult.MODE_IS_ADDED, new_wt))    
        
        if rem_wt.__len__() > 0:
            res.append(AllowedWeaponsComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, rem_wt))
        
        return res
    
    def __compare_weapon_rule_optics(self, old_wr: rules.ArmoryRule.WeaponRule, new_wr: rules.ArmoryRule.WeaponRule) -> WeaponOpticsComparisionResult:
        added_opts = []
        rem_opts = []
        
        old_opts = old_wr.alowed_optics.copy()
        new_opts = new_wr.alowed_optics.copy()
        
        #new optics
        for opt in new_opts:
            if not opt in old_opts:
                added_opts.append(opt)
        
        #removed optics
        for opt in old_opts:
            if not opt in new_opts:
                rem_opts.append(opt)
        
        return self.WeaponOpticsComparisionResult(added_opts, rem_opts)
    
    def _compare_weapon_rule(self, old_wr: rules.ArmoryRule.WeaponRule, new_wr: rules.ArmoryRule.WeaponRule) -> List[WeaponRuleComparisionResult]:
        res = []
        optics_changes = self.__compare_weapon_rule_optics(old_wr, new_wr)
        
        if optics_changes.new_optics.__len__() > 0:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_ADDED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_OPTICS, optics_changes.new_optics))
        if optics_changes.rem_optics.__len__() > 0:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_OPTICS, optics_changes.rem_optics))
        
        if not old_wr.silencer_alowed and new_wr.silencer_alowed:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_ADDED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_SILENCER))
        if old_wr.silencer_alowed and not new_wr.silencer_alowed:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_SILENCER))
        
        if not old_wr.laser_alowed and new_wr.laser_alowed:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_ADDED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_LASER))
        if old_wr.laser_alowed and not new_wr.laser_alowed:
            res.append(WeaponRuleComparisionResult(RuleComparisonResult.MODE_IS_REMOVED, new_wr.weapon_type, WeaponRuleComparisionResult.CHANGE_LASER))
        
        return res
    
    def compare_weapon_rules(self) -> List[WeaponRuleComparisionResult]:
        bef_wrs = self.before.weapon_rules
        after_wrs = self.after.weapon_rules
        res = []
        
        comp_res = self._compare_weapon_rule(bef_wrs.hfw, after_wrs.hfw)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.stg, after_wrs.stg)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.psg, after_wrs.psg)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.lmg, after_wrs.lmg)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.mp, after_wrs.mp)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.ssg, after_wrs.ssg)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        comp_res = self._compare_weapon_rule(bef_wrs.sf, after_wrs.sf)
        if comp_res.__len__() > 0:
            res.extend(comp_res.copy())
        
        return res
    
    def _comp_tactical_setting(self, bef_r: rules.TacticRule.AEnumRuleClass, after_r: rules.TacticRule.AEnumRuleClass) -> TacticalSettingsComparisionResult | None:
        if bef_r.rule < after_r.rule:
            return TacticalSettingsComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, bef_r.id_type, after_r.rule)
        if bef_r.rule > after_r.rule:
            return TacticalSettingsComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, bef_r.id_type, after_r.rule)
        return None
        
    def compare_tactical_settings(self) -> List[TacticalSettingsComparisionResult]:
        res = []
        bef_ts = self.before.tactical_settings
        after_ts = self.after.tactical_settings
        
        comp_res = self._comp_tactical_setting(bef_ts.bandages, after_ts.bandages)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.endurance, after_ts.endurance)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.injuries, after_ts.injuries)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.nighttime_ambience, after_ts.nighttime_ambience)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.primary_weapon_slots, after_ts.primary_weapon_slots)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.regeneration, after_ts.regeneration)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.reloading, after_ts.reloading)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.teammates_abilities, after_ts.teammates_abilities)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self._comp_tactical_setting(bef_ts.teammates_number, after_ts.teammates_number)
        if comp_res is not None:
            res.append(comp_res)
        
        return res

    def __compare_interface_setting(self, setting: int, type: int, old_setting_value: int, new_setting_value: int) -> InterfaceSettingComparisionResult:
        res = None
        if old_setting_value < new_setting_value:
            res = InterfaceSettingComparisionResult(RuleComparisonResult.MODE_IS_UPGRADED, type, setting)
        if old_setting_value > new_setting_value:
            res = InterfaceSettingComparisionResult(RuleComparisonResult.MODE_IS_DOWNGRADED, type, setting)
        return res

    def _compare_interface_combat_settings(self, bef_r: rules.InterfaceRule.Combat, after_r: rules.InterfaceRule.Combat) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_CROSSHAIR, rules.InterfaceRule.TYPE_COMBAT, bef_r.crosshair, after_r.crosshair)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_HITMARKER, rules.InterfaceRule.TYPE_COMBAT, bef_r.hitmarker, after_r.hitmarker)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_ENDURANCE, rules.InterfaceRule.TYPE_COMBAT, bef_r.endurance, after_r.endurance)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_WEAPON_OBJECT_VIEW, rules.InterfaceRule.TYPE_COMBAT, bef_r.weapon_object_view, after_r.weapon_object_view)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_GADGED_INFORMATION, rules.InterfaceRule.TYPE_COMBAT, bef_r.gadged_information, after_r.gadged_information)
        if comp_res is not None:
            res.append(comp_res)
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_CLASS_TECHNIQUE, rules.InterfaceRule.TYPE_COMBAT, bef_r.class_technque, after_r.class_technque)
        if comp_res is not None:
            res.append(comp_res)

        return res

    def _compare_interface_mission_reminder_settings(self, bef_r: rules.InterfaceRule.MissionReminder, after_r: rules.InterfaceRule.MissionReminder) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_CROSSHAIR, rules.InterfaceRule.TYPE_MISSION_REMINDER, bef_r.reminder, after_r.reminder)
        if comp_res is not None:
            res.append(comp_res)

        return res

    def _compare_interface_warnings_settings(self, bef_r: rules.InterfaceRule.Warnings, after_r: rules.InterfaceRule.Warnings) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_DETECTION_VIEW, rules.InterfaceRule.TYPE_WARNINGS, bef_r.detection_view, after_r.detection_view)
        if comp_res is not None:
            res.append(comp_res)

        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_WARNINGS, rules.InterfaceRule.TYPE_WARNINGS, bef_r.warnings, after_r.warnings)
        if comp_res is not None:
            res.append(comp_res)

        return res
    
    def _compare_interface_loot_settings(self, bef_r: rules.InterfaceRule.Loot, after_r: rules.InterfaceRule.Loot) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_MARKING, rules.InterfaceRule.TYPE_LOOT, bef_r.marking, after_r.marking)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_SHADER, rules.InterfaceRule.TYPE_LOOT, bef_r.shader, after_r.shader)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_NOTIFICATION, rules.InterfaceRule.TYPE_LOOT, bef_r.notification, after_r.notification)
        if comp_res is not None:
            res.append(comp_res)

        return res
    
    def _compare_interface_exp_settings(self, bef_r: rules.InterfaceRule.Exp, after_r: rules.InterfaceRule.Exp) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_EXP_MODULE, rules.InterfaceRule.TYPE_EXP, bef_r.exp_module, after_r.exp_module)
        if comp_res is not None:
            res.append(comp_res)

        return res
    
    def _compare_interface_marking_settings(self, bef_r: rules.InterfaceRule.Marking, after_r: rules.InterfaceRule.Marking) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_ENEMIES, rules.InterfaceRule.TYPE_MARKING, bef_r.enemies, after_r.enemies)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_ALLIES, rules.InterfaceRule.TYPE_MARKING, bef_r.allies, after_r.allies)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_TEAMMATES, rules.InterfaceRule.TYPE_MARKING, bef_r.teammates, after_r.teammates)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_OBJECTION_GOALS, rules.InterfaceRule.TYPE_MARKING, bef_r.objection_goals, after_r.objection_goals)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_COMMUNICATION, rules.InterfaceRule.TYPE_MARKING, bef_r.communication, after_r.communication)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_ALARM_SYMBOL, rules.InterfaceRule.TYPE_MARKING, bef_r.alarm_symbol, after_r.alarm_symbol)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_PLACES, rules.InterfaceRule.TYPE_MARKING, bef_r.places, after_r.places)
        if comp_res is not None:
            res.append(comp_res)
        
        return res
    
    def _compare_interface_map_settings(self, bef_r: rules.InterfaceRule.Map, after_r: rules.InterfaceRule.Map) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_MINIMAP, rules.InterfaceRule.TYPE_MAP, bef_r.minimap, after_r.minimap)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_MINIMAP_PULSE_CLOUD, rules.InterfaceRule.TYPE_MAP, bef_r.minimap_pulse_cloud, after_r.minimap_pulse_cloud)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_MINIMAP_ENEMY_SYMBOL, rules.InterfaceRule.TYPE_MAP, bef_r.minimap_enemy_symbol, after_r.minimap_enemy_symbol)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_MINIMAP_ALLIES_SYMBOL, rules.InterfaceRule.TYPE_MAP, bef_r.minimap_allies_symbol, after_r.minimap_allies_symbol)
        if comp_res is not None:
            res.append(comp_res)
        
        return res
    
    def _compare_interface_coop_view_settings(self, bef_r: rules.InterfaceRule.CoopView, after_r: rules.InterfaceRule.CoopView) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_COOP_MODULE, rules.InterfaceRule.TYPE_COOP_VIEW, bef_r.coop_module, after_r.coop_module)
        if comp_res is not None:
            res.append(comp_res)

        return res
    
    def _compare_interface_reminder_place_settings(self, bef_r: rules.InterfaceRule.ReminderPlace, after_r: rules.InterfaceRule.ReminderPlace) -> List[InterfaceSettingComparisionResult]:
        res = []
        
        comp_res = self.__compare_interface_setting(rules.InterfaceRule.SETTING_CURRENT_PLACE, rules.InterfaceRule.TYPE_REMINDER_PLACE, bef_r.current_place, after_r.current_place)
        if comp_res is not None:
            res.append(comp_res)

        return res

    def compare_interface_settings(self) -> List[InterfaceSettingComparisionResult]:
        bef_is = self.before.interface_settings
        after_is = self.after.interface_settings
        res = []
        
        res.extend(self._compare_interface_combat_settings(bef_is.combat, after_is.combat))
        res.extend(self._compare_interface_mission_reminder_settings(bef_is.mission_reminder, after_is.mission_reminder))
        res.extend(self._compare_interface_warnings_settings(bef_is.warnings, after_is.warnings))
        res.extend(self._compare_interface_loot_settings(bef_is.loot, after_is.loot))
        res.extend(self._compare_interface_exp_settings(bef_is.exp, after_is.exp))
        res.extend(self._compare_interface_marking_settings(bef_is.marking, after_is.marking))
        res.extend(self._compare_interface_map_settings(bef_is.map, after_is.map))
        res.extend(self._compare_interface_coop_view_settings(bef_is.coop_view, after_is.coop_view))
        res.extend(self._compare_interface_reminder_place_settings(bef_is.reminder_place, after_is.reminder_place))
        
        return res

    def _compare_general_rule_setting(self, before: bool, after: bool, setting_type: int) -> GeneralRulesComparisionResult | None:
        if rules.RuleGeneral.setting_is_non_key(setting_type):
            if not before and after:
                return GeneralRulesComparisionResult(RuleComparisonResult.MODE_IS_ACTIVATED, setting_type, rules.RuleGeneral.ACTIVE)
            if  before and not after:
                return GeneralRulesComparisionResult(RuleComparisonResult.MODE_IS_DEACTIVATED, setting_type, rules.RuleGeneral.INACTIVE)
        else:
            if not before and after:
                return GeneralRulesComparisionResult(RuleComparisonResult.MODE_IS_ACTIVATED, setting_type, rules.RuleGeneral.KEY_NAME_ENABLED)
            if  before and not after:
                return GeneralRulesComparisionResult(RuleComparisonResult.MODE_IS_DEACTIVATED, setting_type, rules.RuleGeneral.KEY_NAME_DISABLING)
        return None

    def compare_general_rules(self) -> List[GeneralRulesComparisionResult]:
        bef_is = self.before.general_rules
        after_is = self.after.general_rules
        res = []
        
        comp_res = self._compare_general_rule_setting(bef_is.can_use_drone, after_is.can_use_drone, rules.RuleGeneral.SETTING_CAN_USE_DRONE)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_use_nightvision, after_is.can_use_nightvision, rules.RuleGeneral.SETTING_CAN_USE_NIGHTVISION)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_open_map, after_is.can_open_map, rules.RuleGeneral.SETTING_CAN_OPEN_MAP)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_use_optical_camouflage, after_is.can_use_optical_camouflage, rules.RuleGeneral.SETTING_CAN_USE_OPTICAL_CAMOUFLAGE)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_grab_enemies, after_is.can_grab_enemies, rules.RuleGeneral.SETTING_CAN_GRAB_ENEMIES)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_use_close_combat, after_is.can_use_close_combat, rules.RuleGeneral.SETTING_CAN_USE_CLOSE_COMBAT)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_use_class_technique, after_is.can_use_class_technique, rules.RuleGeneral.SETTING_CAN_USE_CLASS_TECHNIQUE)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.can_mark_syncshot, after_is.can_mark_syncshot, rules.RuleGeneral.SETTING_CAN_MARK_SYNCSHOT)
        if comp_res is not None:
            res.append(comp_res)

        # WORLD PARAMS
        comp_res = self._compare_general_rule_setting(bef_is.worlparams.enemy_drones_are_present, after_is.worlparams.enemy_drones_are_present, rules.RuleGeneral.SETTING_ENEMY_DRONES_ARE_PRESENT)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.worlparams.azrael_patrouls_are_active, after_is.worlparams.azrael_patrouls_are_active, rules.RuleGeneral.SETTING_AZRAEL_PATROULS_ARE_ACTIVE)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.worlparams.helicopter_patrouls_are_active, after_is.worlparams.helicopter_patrouls_are_active, rules.RuleGeneral.SETTING_HELICOPTER_PATROULS_ARE_ACTIVE)
        if comp_res is not None:
            res.append(comp_res)
        
        comp_res = self._compare_general_rule_setting(bef_is.worlparams.operation_amber_sky_is_active, after_is.worlparams.operation_amber_sky_is_active, rules.RuleGeneral.SETTING_OPERATION_AMBER_SKY_IS_ACTIVE)
        if comp_res is not None:
            res.append(comp_res)
        
        return res

    def compare(self) -> ComparisionResult:
        return ComparisionResult(
            self.compare_cosmetics(),
            self.compare_allowed_weapons(),
            self.compare_weapon_rules(),
            self.compare_tactical_settings(),
            self.compare_interface_settings(),
            self.compare_general_rules()
        )