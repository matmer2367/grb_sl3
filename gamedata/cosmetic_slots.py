from .cosmetic_types import *

GENDER = 0
CLOTHING_COLOR = 1
FACE = 2
EYECOLOR = 3
HAIR = 4
FACIAL_HAIR = 5
HAIR_COLOR = 6
FACIAL_DETAILS = 7
FACIAL_PAINT = 8
LEFT_ARM_TATTOO = 9
RIGHT_ARM_TATTOO = 10
HEAD_PROTECTION = 11
VESTS = 12
HANDS = 13
PANTS = 14
SHOES = 15
HEADSET = 16
GLASSES = 17
BACKPACK = 18
TOP = 19
FACEMASK = 20
PATCHES = 21
NVG = 22
CQC = 23


C_NAME = 0
C_COSMETIC_TYPE = 1

R_LENGTH = C_COSMETIC_TYPE+1

data = [
    "gender", BODY,
    "clothing color", CLOTHING_COLOR,
    "face", BODY,
    "eyecolor", BODY,
    "hair", BODY,
    "facial hair", BODY,
    "hair color", BODY,
    "facial details", BODY,
    "facial paint", BODY,
    "left arm tattoo", BODY,
    "right arm tattoo", BODY,
    "head protection", GEAR_SKINS,
    "vests", GEAR_SKINS,
    "hands", GEAR_SKINS,
    "pants", GEAR_SKINS,
    "shoes", GEAR_SKINS,
    "headset", ACCESSORIES,
    "glasses", ACCESSORIES,
    "backpack", ACCESSORIES,
    "top", ACCESSORIES,
    "facemask", ACCESSORIES,
    "patches", ACCESSORIES,
    "nvg", ACCESSORIES,
    "cqc", ACCESSORIES
]