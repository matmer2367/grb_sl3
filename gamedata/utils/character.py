class IncEnumClassMeta:
    def __init__(self, max_num: int):
        self.max_enum_num = max_num

class Operator:
    JOSHUA = 0
    ARMAAN = 1
    DANIEL = 2
    DWIGHT_TAYLOR = 3
    FIXIT = 4
    GENERAL_GENERISCH = 5
    KAMY = 6
    KUNAL = 7
    LEON = 8
    PAUL_DIXON = 9
    SAMMY = 10
    VASILY = 11
    
    meta = IncEnumClassMeta(VASILY)

operator_string_names = {
    Operator.JOSHUA: "JOSHUA",
    Operator.ARMAAN: "ARMAAN",
    Operator.DANIEL: "DANIEL",
    Operator.DWIGHT_TAYLOR: "DWIGHT TAYLOR",
    Operator.FIXIT: "FIXIT",
    Operator.GENERAL_GENERISCH: "GENERISCH",
    Operator.KAMY: "KAMY",
    Operator.KUNAL: "KUNAL",
    Operator.LEON: "LEON",
    Operator.PAUL_DIXON: "PAUL DIXON",
    Operator.SAMMY: "SAMMY",
    Operator.VASILY: "VASILY"
}

class Hair:
    CUT_5_MM = 0
    AFRO_B = 1
    DUTT = 2
    SHORT_B = 3
    SHORT_C = 4
    MILITAIR_CUT = 5
    CURLY_MILITAIR_CUT = 6
    POMPADOUR = 7
    SCUFFY = 8
    UNDERCUT = 9
    PLAIT = 10
    
    meta = IncEnumClassMeta(PLAIT)

hair_string_names = {
    Hair.CUT_5_MM: "5 MM CUT",
    Hair.AFRO_B: "AFRO B",
    Hair.DUTT: "DUTT",
    Hair.SHORT_B: "SHORT B",
    Hair.SHORT_C: "SHORT C",
    Hair.MILITAIR_CUT: "MILITARY CUT",
    Hair.CURLY_MILITAIR_CUT: "CURLY MILITARY CUT",
    Hair.POMPADOUR: "POMPADOUR",
    Hair.SCUFFY: "SCUFFY",
    Hair.UNDERCUT: "UNDERCUT",
    Hair.PLAIT: "PLAIT"
}

class HairColor:
    BLACK = 0
    RED = 1
    BROWN = 2
    GREY = 3
    
    meta = IncEnumClassMeta(GREY)


hair_color_string_names = {
    HairColor.BLACK: "BLACK",
    HairColor.RED: "RED",
    HairColor.BROWN: "BROWN",
    HairColor.GREY: "GREY"
}

class EyeColor:
    BLACK = 0
    DARKBROWN = 1
    BLUE = 2
    DARKBLUE = 3
    DARKGREEN = 4
    BRIGHTBROWN = 5
    GREY = 6
    
    meta = IncEnumClassMeta(GREY)

eyecolor_string_names = {
    EyeColor.BLACK: "BLACK",
    EyeColor.DARKBROWN: "BROWN",
    EyeColor.BLUE: "BLUE",
    EyeColor.DARKBLUE: "DARKBLUE",
    EyeColor.DARKGREEN: "DARKGREEN",
    EyeColor.GREY: "GREY"
}

class Beard:
    NONE = 0
    MUSTACHE_A = 1
    MUSTACHE_B = 2
    MUSTACHE_C = 3
    MUSTACHE_D = 4
    
    meta = IncEnumClassMeta(MUSTACHE_D)

beard_string_names = {
    Beard.NONE: "NONE",
    Beard.MUSTACHE_A: "MUSTACHE A",
    Beard.MUSTACHE_B: "MUSTACHE B",
    Beard.MUSTACHE_C: "MUSTACHE C",
    Beard.MUSTACHE_D: "MUSTACHE D"
}

class ClothingColor:
    BLACK = 0
    BLUE = 1
    RED = 2
    OLIVE_GREEN = 3
    DEFAULT = 4
    
    meta = IncEnumClassMeta(DEFAULT)

clothingcolor_string_names = {
    ClothingColor.BLACK: "BLACK",
    ClothingColor.BLUE: "BLUE",
    ClothingColor.RED: "RED",
    ClothingColor.OLIVE_GREEN: "OLIVE GREEN",
    ClothingColor.DEFAULT: "DEFAULT"
}

class Head:
    NONE = 0
    BLACK_ARROW_3E = 1
    FLAG_BEARER_CAP_511 = 2
    FLAG_BEARER_CAP_511_ALT = 3
    ACH_HELMET = 4
    ACH_HELMET_COVERED = 5
    BARETT = 6
    FIELDCAP = 7
    FUTURE_SOLDIER = 8
    GENERIC_BOONIE_HAT = 9
    MILITARY_BARETT = 10
    SURVIVOR_BANDANA = 11
    
    meta = IncEnumClassMeta(NONE)

head_string_names = {
    Head.NONE: "NONE",
    Head.BLACK_ARROW_3E: "3E BLACK ARROW",
    Head.FLAG_BEARER_CAP_511: "5.11 FLAG BEARER CAP",
    Head.FLAG_BEARER_CAP_511_ALT: "5.11 FLAG BEARER CAP ALT.",
    Head.ACH_HELMET: "ACH-HELMET",
    Head.ACH_HELMET_COVERED: "ACH-HELMET (COVERED)",
    Head.BARETT: "BARETT",
    Head.FIELDCAP: "FIELDCAP",
    Head.FUTURE_SOLDIER: "FUTURE-SOLDIER-HELMET",
    Head.GENERIC_BOONIE_HAT: "GENERIC BOONIE HAT",
    Head.MILITARY_BARETT: "MILITARYBARETT",
    Head.SURVIVOR_BANDANA: "SURVIVOR BANDANA"
}

class Vest:
    NONE = 0
    SWAT_VEST = 1
    CYRE_CPC = 2
    HILLS_VEST = 3
    BLACKHAWK_STRIKE = 4
    WOLVES_VEST = 5
    FUTURE_SOLDIER_VEST =  6
    VEST_SAFARILAND_V1_OVERT_CARRIER = 7

    meta = IncEnumClassMeta(BLACKHAWK_STRIKE)

vest_string_names= {
    Vest.NONE: "NONE",
    Vest.SWAT_VEST: "SWAT VEST",
    Vest.CYRE_CPC: "CYRE CPC",
    Vest.HILLS_VEST: "HILLS VEST",
    Vest.BLACKHAWK_STRIKE: "BLACKHAWK STRIKE",
    Vest.WOLVES_VEST: "WOLFES VEST",
    Vest.FUTURE_SOLDIER_VEST: "FUTURE-SOLDIER VEST",
    Vest.VEST_SAFARILAND_V1_OVERT_CARRIER: "VEST SAFARILAND OVERT CARRIER"
}

class Hands:
    NONE = 0
    PROTEKTOR_GLOVE = 1
    ENERGY_PUNCHGLOVE = 2
    
    meta = IncEnumClassMeta(PROTEKTOR_GLOVE)

hands_string_names= {
    Hands.NONE: "NONE",
    Hands.PROTEKTOR_GLOVE: "PROTEKTOR GLOVE",
    Hands.ENERGY_PUNCHGLOVE: "ENERGY-PUNCHGLOVE"
}

class Pants:
    SURVIVOR_PANTS = 0
    JEANS = 1
    PANT_FIXIT = 2
    COMBAT_PANTS = 3
    
    meta = IncEnumClassMeta(SURVIVOR_PANTS)

pants_string_names= {
    Pants.PANT_FIXIT: "PANTS FIXIT",
    Pants.JEANS: "JEANS",
    Pants.COMBAT_PANTS: "COMBAT PANTS",
    Pants.SURVIVOR_PANTS: "SURVIVOR PANTS"
}

class Boots:
    NAVY = 0
    RANGER = 1
    
    meta = IncEnumClassMeta(RANGER)

boots_string_names= {
    Boots.NAVY: "NAVY",
    Boots.RANGER: "RANGER"
}

class Headset:
    NONE = 0
    
    meta = IncEnumClassMeta(NONE)

headset_string_names= {
    Headset.NONE: "NONE"
}

class Glasses:
    NONE = 0
    OAKLEY_JAWBREAKER = 1
    JOHNKOZAKS = 2
    BALISTIC_FULLARMOR = 3
    
    meta = IncEnumClassMeta(JOHNKOZAKS)

glasses_string_names= {
    Glasses.NONE: "NONE",
    Glasses.OAKLEY_JAWBREAKER: "OAKLEY JAWBREAKER",
    Glasses.JOHNKOZAKS: "JOHN KOZAKS GLASSES",
    Glasses.BALISTIC_FULLARMOR: "BALISTIC FULL ARMOR GLASSES"
}

class Backpack:
    NONE = 0
    FURYS_CRYE_AVS = 1
    
    meta = IncEnumClassMeta(FURYS_CRYE_AVS)

backpack_string_names= {
    Backpack.NONE: "NONE",
    Backpack.FURYS_CRYE_AVS: "FURYS CRYE AVS"
}

class Top:
    OLD_TSHIRT = 0
    OPERATIONAL_CYRE_64 = 1
    JACKET_GORKA_4 = 2
    ARMORED_RAINJACKET = 3
    LEATHERJACKET = 4
    
    meta = IncEnumClassMeta(OPERATIONAL_CYRE_64)

top_string_names= {
    Top.OLD_TSHIRT: "OLD TSHIRT",
    Top.OPERATIONAL_CYRE_64: "OPERATIONAL CYRE 64",
    Top.JACKET_GORKA_4: "JACKET GORKA 4",
    Top.ARMORED_RAINJACKET: "ARMORED RAINJACKET",
    Top.LEATHERJACKET: "LEATHERJACKET"
}

class Mask:
    NONE = 0
    FUTURE_SOLDIER = 1
    NINJA_HALFMASK = 2
    FLIR_NYX_7 = 3
    HELMET_3E_ECLIPSE_BALACLAVA = 4
    SNIPER_BALACLAVA = 5
    BULLETPROOF_STEEL_SKULL = 6
    BULLETPROOF_SKULLMASK = 7
    
    meta = IncEnumClassMeta(HELMET_3E_ECLIPSE_BALACLAVA)

mask_string_names= {
    Mask.NONE: "NONE",
    Mask.FUTURE_SOLDIER: "FUTURE SOLDIER",
    Mask.NINJA_HALFMASK: "NINJA HALFMASK",
    Mask.FLIR_NYX_7: "FLIR NYX 7",
    Mask.HELMET_3E_ECLIPSE_BALACLAVA: "HELMET 3E ECLIPSE BALACLAVA",
    Mask.SNIPER_BALACLAVA: "SNIPER BALAKLAVA",
    Mask.BULLETPROOF_STEEL_SKULL: "BULLETPROOF MASK STEEL SKULL",
    Mask.BULLETPROOF_SKULLMASK: "BULLETPROOF SKULLMASK"
}

class Patch:
    NONE = 0
    POLICE = 1
    
    meta = IncEnumClassMeta(POLICE)

patch_string_names= {
    Patch.POLICE: "POLICE",
    Patch.NONE: "NONE"
}

class Nightgoggles:
    NONE = 0
    
    meta = IncEnumClassMeta(NONE)

nightgoggles_string_names= {
    Nightgoggles.NONE: "NONE"
}

class Knife:
    SIMPLE = 0
    TASK_J = 1
    SKAR_TESTUDO = 2
    
    meta = IncEnumClassMeta(SKAR_TESTUDO)

knife_string_names = {
    Knife.SIMPLE: "SIMPLE",
    Knife.TASK_J: "TASK_J",
    Knife.SKAR_TESTUDO: "SKAR TESTUDO"
}

class FaceDrawing:
    NONE = 0
    BLACK_COLOR_I = 1
    BLACK_COLOR_B = 2
    BLACK_COLOR_A = 3
    
    meta = IncEnumClassMeta(NONE)

face_drawing_string_names = {
    FaceDrawing.NONE: "NONE",
    FaceDrawing.BLACK_COLOR_I: "BLACK COLOR I",
    FaceDrawing.BLACK_COLOR_B: "BLACK COLOR B",
    FaceDrawing.BLACK_COLOR_A: "BLACK COLOR A"
}

class FaceDetails:
    NONE = 0
    SCAR_B = 1

face_details_string_names = {
    FaceDetails.NONE: "NONE",
    FaceDetails.SCAR_B: "SCAR_B"
}
