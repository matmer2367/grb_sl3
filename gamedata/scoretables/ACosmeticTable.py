from gamedata.utils import character, rules

MIN_SCORE = -9999999999

class ACosmeticTable:
    def __init__(self):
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
                            character.HairColor.BLACK,
                            character.HairColor.BROWN,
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
                            character.ClothingColor.BLUE,
                            character.ClothingColor.OLIVE_GREEN,
                            character.ClothingColor.BLACK
                        ],
                    "HEAD": [
                            character.Head.NONE
                        ],
                    "VEST": [
                            character.Vest.HILLS_VEST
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
                            character.Top.OPERATIONAL_CYRE_64
                        ],
                    "MASK": [
                            character.Mask.NONE
                        ],
                    "PATCH": [
                            character.Patch.POLICE
                        ],
                    "NIGHTGOGGLES": [
                            character.Nightgoggles.NONE
                        ],
                    "KNIFE": [
                        character.Knife.SIMPLE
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
        self.score_credits = {}
        self.score_kills = {}
