from . ACosmeticTable import ACosmeticTable, MIN_SCORE
from gamedata.utils import character, rules

class TheHunted(ACosmeticTable):
    def __init__(self):
        super().__init__()
        self.start_cosmetic_unlock = self.start_cosmetic_unlock = {
            MIN_SCORE: {
                "COSMETIC": {
                    "OPERATOR": [
                            character.Operator.JOSHUA,
                            character.Operator.ARMAAN,
                            character.Operator.DANIEL,
                            character.Operator.DWIGHT_TAYLOR,
                            character.Operator.FIXIT,
                            character.Operator.GENERAL_GENERISCH,
                            character.Operator.KAMY,
                            character.Operator.KUNAL,
                            character.Operator.LEON,
                            character.Operator.PAUL_DIXON,
                            character.Operator.SAMMY,
                            character.Operator.VASILY
                        ],
                    "HAIRSTYLE": [
                            character.Hair.CUT_5_MM,
                            character.Hair.AFRO_B,
                            character.Hair.DUTT,
                            character.Hair.SHORT_B,
                            character.Hair.SHORT_C,
                            character.Hair.MILITAIR_CUT,
                            character.Hair.CURLY_MILITAIR_CUT,
                            character.Hair.POMPADOUR,
                            character.Hair.SCUFFY,
                            character.Hair.UNDERCUT,
                            character.Hair.PLAIT
                        ],
                    "HAIRCOLOR": [
                            character.HairColor.GREY
                        ],
                    "EYECOLOR": [
                            character.EyeColor.BLACK,
                            character.EyeColor.DARKBROWN,
                            character.EyeColor.BLUE,
                            character.EyeColor.DARKBLUE,
                            character.EyeColor.DARKGREEN,
                            character.EyeColor.GREY
                        ],
                    "BEARDTYPE": [
                            character.Beard.NONE,
                            character.Beard.MUSTACHE_A,
                            character.Beard.MUSTACHE_B,
                            character.Beard.MUSTACHE_C,
                            character.Beard.MUSTACHE_D
                        ],
                    
                    "CLOTHING_COLOR": [
                            character.ClothingColor.RED
                        ],
                    "HEAD": [
                            character.Head.NONE
                        ],
                    "VEST": [
                            character.Vest.NONE
                        ],
                    "HANDS": [
                            character.Hands.NONE
                        ],
                    "PANTS": [
                            character.Pants.JEANS
                        ],
                    "BOOTS": [
                            character.Boots.RANGER
                        ],
                    
                    "HEADSET": [
                            character.Headset.NONE
                        ],
                    "GLASSES": [
                            character.Glasses.NONE
                        ],
                    "BACKPACK": [
                            character.Backpack.NONE
                        ],
                    "TOP": [
                            character.Top.LEATHERJACKET
                        ],
                    "MASK": [
                            character.Mask.BULLETPROOF_SKULLMASK
                        ],
                    "PATCH": [
                            character.Patch.NONE
                        ],
                    "NIGHTGOGGLES": [
                            character.Nightgoggles.NONE
                        ],
                    "KNIFE": [
                        character.Knife.SKAR_TESTUDO
                    ],
                    "FACE DRAWING": [
                        character.FaceDrawing.NONE
                    ],
                    "FACE DETAILS": [
                        character.FaceDetails.NONE
                    ]
                }
            }
        }
        
        self.score_credits = {
            MIN_SCORE: {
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
                    "GENERAL": rules.RuleGeneral(map_open=True, can_grab_enemies=True, close_combat=True)
                }
            },
            -1000: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(can_grab_enemies=False, close_combat=False)
                },
                "COSMETIC": {
                    "TOP": [character.Top.OPERATIONAL_CYRE_64],
                    "KNIFE": [character.Knife.SIMPLE],
                    "MASK": [character.Mask.NONE],
                }
            },
            0: {
                "RULE": {
                    "TACTICAL_SETTING": [
                        rules.TacticRule.Injuries(rules.TacticRule.Injuries.LVL2)
                    ]
                },
                "COSMETIC": {
                    "PATCH": [character.Patch.POLICE],
                    "VEST": [character.Vest.HILLS_VEST],
                    "CLOTHING_COLOR": [character.ClothingColor.OLIVE_GREEN],
                    "HAIRCOLOR": [character.HairColor.BLACK]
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
                "RULE":{
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.MP
                            ]
                    },
                    "GENERAL": rules.RuleGeneral(
                        can_grab_enemies=True,
                        close_combat=True
                    )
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
                    "TACTICAL_SETTING": [rules.TacticRule.Reloading(rules.TacticRule.Reloading.LVL2)]
                }
            },
            6000: {
                "COSMETIC": {
                    "KNIFE": [character.Knife.SKAR_TESTUDO]
                },
                "RULE": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.PSG,
                                [rules.ArmoryRule.OpticTypes.ACSS],
                                False,
                                False
                            ),
                        ],
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.PSG,
                                rules.ArmoryRule.WeaponTypes.STG
                            ],
                    }
                }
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
                    "TACTICAL_SETTING": [
                        rules.TacticRule.Endurance(rules.TacticRule.Endurance.LVL3)
                    ],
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
                                False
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
                    "GENERAL": rules.RuleGeneral(nightvision=True)
                }
            },
            12000: {
                "RULE": {
                    "ARMORY": {
                        "ALLOWED_WEAPONS": [
                                rules.ArmoryRule.WeaponTypes.SSG
                            ],
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.HFW,
                                [],
                                True,
                                True
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.SSG,
                                [rules.ArmoryRule.OpticTypes.T5XI],
                                False,
                                False
                            )
                        ]
                    },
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
                            ),
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.MP,
                                [
                                    rules.ArmoryRule.OpticTypes.PANORAMIC_SIGHT,
                                    rules.ArmoryRule.OpticTypes.LEUPOLD_HOLOSIGHT,
                                    rules.ArmoryRule.OpticTypes.COMPM4,
                                    rules.ArmoryRule.OpticTypes.MICROT1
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
                "COSMETIC": {
                    "MASK": [character.Mask.HELMET_3E_ECLIPSE_BALACLAVA]
                },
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
                        ),
                      rules.InterfaceRule.Marking(
                          rules.InterfaceRule.DYNAMIC,
                          rules.InterfaceRule.NEVER,
                          rules.InterfaceRule.NEVER,
                          rules.InterfaceRule.DYNAMIC,
                          rules.InterfaceRule.DYNAMIC,
                          rules.InterfaceRule.NEVER,
                          rules.InterfaceRule.DYNAMIC
                      )
                   ]
                }
            },
            45000: {
                "COSMETIC": {
                    "GLASSES": [character.Glasses.NONE],
                    "MASK": [character.Mask.NONE],
                    "HEAD": [character.Head.NONE]
                }
            },
            150000: {
                "RULES": {
                    "ARMORY": {
                        "WEAPON": [
                            rules.ArmoryRule.WeaponRule(
                                rules.ArmoryRule.WeaponTypes.MP,
                                [],
                                True,
                                True
                            )
                        ]
                    }
                }
            },
            190000: {
                "COSMETIC": {
                    "MASK": [character.Mask.NINJA_HALFMASK]
                }
            },
            200000: {
                "COSMETIC": {
                    "HAIRCOLOR": [character.HairColor.GREY],

                }
            },
            500000: {
                "RULES": {
                    "TACTICAL_SETTING": [
                        rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL2)
                    ]
                }
            },
            2000000: {
                "RULES": {
                    "TACTICAL_SETTING": [
                        rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL3)
                    ]
                }
            },
            50000000: {
                "RULES": {
                    "TACTICAL_SETTING": [
                        rules.TacticRule.TeammatesNumber(rules.TacticRule.TeammatesNumber.LVL4)
                    ]
                }
            }
        }
        self.score_kills = { # score increases by headshots
            300: {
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
                        helicopter_patrouls_are_active=True,
                        azrael_patrouls_are_active=True
                    )
                },
                
            },
            400: {
                "RULE": {
                    "GENERAL": rules.RuleGeneral(
                        enemy_drones_are_present=True,
                        operation_amber_sky_is_active=True
                    )
                }
            }
        }