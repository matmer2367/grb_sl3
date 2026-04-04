from . ACosmeticTable import ACosmeticTable
from gamedata.utils import character, rules


class SpecOps(ACosmeticTable):
    def __init__(self):
        super().__init__()
        self.score_credits = {
            0: {
                "RULE": {
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.HFW,
                                rules.ArmoryRule.WeaponTypes.MP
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
                                [rules.ArmoryRule.OpticTypes.BUILT_IN_OPTIC,rules.ArmoryRule.OpticTypes.TA31H],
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
                        rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL2),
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
                            rules.InterfaceRule.NEVER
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
                            rules.InterfaceRule.DYNAMIC,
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
                    "GENERAL": rules.RuleGeneral(map_open=True)
                }
            },
            500: {
                "COSMETIC": {
                    "HANDS": [character.Hands.PROTEKTOR_GLOVE]
                }
            },
            1000: {
                "COSMETIC": {
                    "HEAD": [character.Head.FIELDCAP]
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
            2000: {
                "COSMETIC": {
                    "HEAD": [character.Head.GENERIC_BOONIE_HAT]
                }
            },
            3000: {
                "COSMETIC": {
                    "MASK": [character.Mask.FUTURE_SOLDIER]
                },
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.Bandages(rules.TacticRule.Bandages.LVL2)]
                }
            },
            4000: {
                "COSMETIC": {
                    "MASK": [character.Mask.NINJA_HALFMASK]
                },
                "RULE": {
                    "GENERAL": rules.RuleGeneral(class_technique=True),
                    "INTERFACE_SETTING": [rules.InterfaceRule.Combat( #Activates Class technique HUD
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.ALWAYS,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC
                    )]
                }
            },
            5000: {
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.Reloading(rules.TacticRule.Reloading.LVL2)],
                    "GENERAL": rules.RuleGeneral(
                        can_grab_enemies=True,
                        close_combat=True
                    )
                }
            },
            6000: {
                "COSMETIC": {
                    "KNIFE": [character.Knife.SKAR_TESTUDO]
                },
            },
            7000: {
                "COSMETIC": {
                    "MASK": [character.Mask.SNIPER_BALACLAVA]
                },
                "RULE": {
                   "TACTICAL_SETTING": [rules.TacticRule.Regeneration(rules.TacticRule.Regeneration.LVL2)] 
                }
            },
            8000: {
                "RULE": {
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.PSG
                            ],
                    }
                }
            },
            9000: {
                "COSMETIC": {
                    "GLASSES": [character.Glasses.BALISTIC_FULLARMOR]
                },
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [rules.ArmoryRule.OpticTypes.SLX5],
                                False,
                                False
                            ),
                        ]
                    }
                }
            },
            10000: {
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.HFW,
                                [],
                                True,
                                True
                            )
                        ]
                    }
                }
            },
            11000: {
                "COSMETIC": {
                    "TOP": [character.Top.ARMORED_RAINJACKET],
                    "CLOTHING_COLOR": [character.ClothingColor.BLACK],
                    "HEAD": [character.Head.MILITARY_BARETT]
                },
                "RULE": {
                    "GENERAL": rules.RuleGeneral(nightvision=True),
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [rules.ArmoryRule.OpticTypes.ACSS],
                                False,
                                False
                            ),
                        ]
                    }
                }
            },
            12000: {
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.Bandages(rules.TacticRule.Bandages.LVL3)]
                }
            },
            13000: {
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [rules.ArmoryRule.OpticTypes.VC16],
                                True,
                                False
                            )
                        ]
                    }
                }
            },
            14000: {
                "RULE": {
                    "ARMORY":{
                        "ALLOWED_WEAPONS": [rules.ArmoryRule.WeaponTypes.STG]
                    },
                    "TACTICAL_SETTING": [rules.TacticRule.PrimaryWeaponSlots(rules.TacticRule.PrimaryWeaponSlots.LVL2)]
                }
            },
            15000: {
                "COSMETIC": {
                    "VEST": [character.Vest.VEST_SAFARILAND_V1_OVERT_CARRIER]
                },
                "RULE": {
                    "TACTICAL_SETTING": [
                        rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL3),
                        rules.TacticRule.Bandages(rules.TacticRule.Bandages.LVL2)
                    ],
                }
            },
            16000: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(optical_camouflage=True),
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.STG,
                                [
                                    rules.ArmoryRule.OpticTypes.COMPM4,
                                    rules.ArmoryRule.OpticTypes.DOTSIGHT_RU_G33,
                                    rules.ArmoryRule.OpticTypes.EXPS3XG33
                                ],
                                False,
                                True
                            )
                        ]
                    }
                }
            },
            17000: {
                "COSMETIC": {
                    "VEST": [character.Vest.FUTURE_SOLDIER_VEST]
                },
                "RULE": {
                    "GENERAL": rules.RuleGeneral(drone=True),
                    "RULE": {
                        "TACTICAL_SETTING": [
                            rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL4)
                        ],
                    },
                    "INTERFACE_SETTING": [
                        rules.InterfaceRule.Combat(
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.ALWAYS,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC
                        )
                    ]
                }
            },
            18000: {
                "RULE": {
                    "INTERFACE_SETTING": [
                        rules.InterfaceRule.Warnings(
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.NONE
                        )]
                }
            },
            19000: {
                "COSMETIC": {
                    "TOP": [character.Top.JACKET_GORKA_4]
                }
            },
            20000: {
                "RULE": {
                   "TACTICAL_SETTING": [rules.TacticRule.Regeneration(rules.TacticRule.Regeneration.LVL3)] 
                }
            },
            21000: {
                "RULE": {
                   "INTERFACE_SETTING": [
                      rules.InterfaceRule.Map(
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC
                        )
                   ]
                }
            },
            30000: {
                "RULE": {
                   "INTERFACE_SETTING": [
                      rules.InterfaceRule.Map(
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.DYNAMIC,
                            rules.InterfaceRule.NEVER,
                            rules.InterfaceRule.NEVER
                        )
                   ]
                }
            }
        }
        self.score_kills = {
            1500: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        helicopter_patrouls_are_active=True
                    )
                }
            },
            3000: {
                "COSMETIC": {
                    "CLOTHING_COLOR": [
                            character.ClothingColor.RED
                        ],
                    "PATCH": [
                            character.Patch.NONE
                        ],
                    "FACE DETAILS": [
                        character.FaceDetails.SCAR_B
                    ]
                },
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        azrael_patrouls_are_active=True
                    )
                }
            },
            4500: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        enemy_drones_are_present=True
                    )
                },
                "COSMETIC": {
                    "FACE DRAWING": [
                        character.FaceDrawing.BLACK_COLOR_A
                    ],
                }
            },
            5500: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(operation_amber_sky_is_active=True)
                },
                "COSMETIC": {
                    "FACE DRAWING": [
                        character.FaceDrawing.BLACK_COLOR_I
                    ],
                }
            },
            20000: {
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL2)]
                }
            },
            90000: {
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL3)]
                }
            },
            160000: {
                "RULE": {
                    "TACTICAL_SETTING": [rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL4)]
                }
            },
        }