from . ACosmeticTable import ACosmeticTable
from gamedata.utils import character, rules

class SerialKiller(ACosmeticTable):
    def __init__(self):
        super().__init__()
        self.score_credits = {
            0: {
                "RULE": {
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.HFW
                            ],
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.HFW,
                                [],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.LMG,
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.MP,
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.SF,
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.SSG,
                                [rules.ArmoryRule.OpticTypes.DIGITAL_OPTIC],
                                False,
                                False
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.STG,
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC],
                                False,
                                False
                            )
                        ]
                    },
                    "TACTICAL_SETTING": [
                        rules.TacticRule.Bandages(rules.TacticRule.Bandages.LVL1),
                        rules.TacticRule.Endurance(rules.TacticRule.Endurance.LVL1),
                        rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL1),
                        rules.TacticRule.NighttimeAmbience(rules.TacticRule.NighttimeAmbience.LVL1),
                        rules.TacticRule.PrimaryWeaponSlots(rules.TacticRule.PrimaryWeaponSlots.LVL1),
                        rules.TacticRule.Regeneration(rules.TacticRule.Regeneration.LVL1),
                        rules.TacticRule.Reloading(rules.TacticRule.Reloading.LVL1),
                        rules.TacticRule.TeammatesAbilities(rules.TacticRule.TeammatesAbilities.LVL1),
                        rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL1)
                    ],
                    "INTERFACE_SETTING": [
                        rules.InterfaceRule.Combat(
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.ALWAYS,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC
                        ),
                        rules.InterfaceRule.MissionReminder(
                            rules.InterfaceRule.NEVER
                        ),
                        rules.InterfaceRule.Warnings(
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NONE
                        ),
                        rules.InterfaceRule.Loot(
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC
                        ),
                        rules.InterfaceRule.Exp(
                            rules.InterfaceRule.NEVER
                        ),
                        rules.InterfaceRule.Marking(
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC
                        ),
                        rules.InterfaceRule.Map(
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER
                        ),
                        rules.InterfaceRule.CoopView(
                            rules.InterfaceRule.NEVER
                        ),
                        rules.InterfaceRule.ReminderPlace(
                            rules.InterfaceRule.NEVER
                        )
                    ],
                    "GENERAL": rules.RuleGeneral()
                }
            },
            500: {
                "COSMETIC": {
                    "HANDS": [character.Hands.PROTEKTOR_GLOVE]
                }
            },
            900: {
                "COSMETIC": {
                    "MASK": [character.Mask.FUTURE_SOLDIER]
                }
            },
            2300: {
                "COSMETIC": {
                    "BACKPACK": [character.Backpack.FURYS_CRYE_AVS]
                }
            },
            4500: {
                "COSMETIC": {
                    "VEST": [character.Vest.WOLVES_VEST]
                },
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL2)]
                }
            },
            12000: {
                "COSMETIC": {
                    "MASK": [character.Mask.NINJA_HALFMASK]
                },
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.HFW,
                                [],
                                True,
                                False
                            )
                        ]
                    }
                }
            },
            30000: {
                "COSMETIC": {
                    "MASK": [character.Mask.FLIR_NYX_7]
                },
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [],
                                True,
                                False
                            )
                        ]
                    }
                }
            },
            60000: {
                "COSMETIC": {
                    "MASK": [character.Mask.HELMET_3E_ECLIPSE_BALACLAVA]
                },
                "TACTICAL_SETTING": rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL3)
            }
        }
        self.score_kills = {
            3000: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        helicopter_patrouls_are_active=True
                    )
                }
            },
            5000: {
                "COSMETIC": {
                    "KNIFE": [character.Knife.TASK_J]
                },
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        can_grab_enemies=True,
                        close_combat=True,
                        helicopter_patrouls_are_active=True
                    ),
                    "TACTICAL_SETTING": [rules.TacticRule.Reloading(rules.TacticRule.Reloading.LVL2)]
                }
            },
            8000: {
                "COSMETIC": {
                    "KNIFE": [character.Knife.SKAR_TESTUDO]
                },
                "RULE": {
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.PSG
                            ],
                    }
                }
            },
            8500: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        can_grab_enemies=True,
                        close_combat=True,
                        azrael_patrouls_are_active=True,
                        helicopter_patrouls_are_active=True
                    ),
                    "TACTICAL_SETTING": [rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL2)]
                }
            },
            10000: {
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.HFW,
                                [],
                                False,
                                True
                            )
                        ]
                    },
                    "GENERAL": rules.RuleGeneral(enemy_drones_are_present=True)
                }
            },
            13000: {
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [],
                                False,
                                True
                            )
                        ]
                    },
                    "TACTICAL_SETTING": [rules.TacticRule.PrimaryWeaponSlots(rules.TacticRule.PrimaryWeaponSlots.LVL2)]
                }
            }
        }