SETTING = 0
COSMETIC = 1
COSMETIC_RANDOM_PERMA = 2
COSMETIC_RANDOM_PER_UNLOCK = 3
WEAPON_BUY_PERMISSION = 4
WEAPON_USAGE_PERMISSION = 5
WEAPON_ATTACHEMENT_PERSMISSON = 6
GADGET_BUY_PERMISSION = 7
VEHICLE_TO_SPAWN = 8
CLASS_TO_USE = 9
RULE_IN_TEXT = 10

C_NAME = 0
C_RANDOMIZATION_REQ = 1

R_LENGTH = C_RANDOMIZATION_REQ+1

data = [
    "setting", False,
    "cosmetic", False,
    "cosmetic random perma", True,
    "cosmetic random per unlock", True,
    "weapon buy permission", False,
    "weapon usage permission", False,
    "weapon attachement permission", False,
    "gadged buy permission", False,
    "vehicle to spawn", False,
    "class to use", False,
    "rule in text", False
]