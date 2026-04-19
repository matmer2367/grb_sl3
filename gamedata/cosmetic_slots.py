from .cosmetic_types import *

GENDER = 0
FACE = 1
EYECOLOR = 2
HAIR = 3
FACIAL_HAIR = 4
HAIR_COLOR = 5
FACIAL_DETAILS = 6
FACIAL_PAINT = 7
LEFT_ARM_TATTOO = 8
RIGHT_ARM_TATTOO = 9
HEAD_PROTECTION = 10
HEAD_PROTECTION_COLOR = 11
VESTS = 12
VESTS_COLOR = 13
HANDS = 14
HANDS_COLOR = 15
PANTS = 16
PANTS_COLOR = 17
SHOES = 18
SHOES_COLOR = 19
HEADSET = 20
HEADSET_COLOR = 21
GLASSES = 22
GLASSES_COLOR = 23
BACKPACK = 24
BACKPACK_COLOR = 25
TOP = 26
TOP_COLOR = 27
FACEMASK = 28
FACEMASK_COLOR = 29
PATCHES = 30
NVG = 31
NVG_COLOR = 32
CQC = 33
CQC_COLOR = 34

C_NAME = 0
C_COSMETIC_TYPE = 1

R_LENGTH = C_COSMETIC_TYPE+1

data = [
	"gender", BODY,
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
	"head protection color", CLOTHING_COLOR,
	"vests", GEAR_SKINS,
	"vests color", CLOTHING_COLOR,
	"hands", GEAR_SKINS,
	"hands color", CLOTHING_COLOR,
	"pants", GEAR_SKINS,
	"pants color", CLOTHING_COLOR,
	"shoes", GEAR_SKINS,
	"shoes color", CLOTHING_COLOR,
	"headset", GEAR_SKINS,
	"headset color", CLOTHING_COLOR,
	"glasses", GEAR_SKINS,
	"glasses color", CLOTHING_COLOR,
	"backpack", GEAR_SKINS,
	"backpack color", CLOTHING_COLOR,
	"top", ACCESSORIES,
	"top color", CLOTHING_COLOR,
	"facemask", ACCESSORIES,
	"facemask color", CLOTHING_COLOR,
	"patches", ACCESSORIES,
	"nvg", ACCESSORIES,
	"nvg color", CLOTHING_COLOR,
	"cqc", ACCESSORIES,
	"cqc color", CLOTHING_COLOR,
]