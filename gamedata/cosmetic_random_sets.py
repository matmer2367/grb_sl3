from . import cosmetics

SET_GENDER = 0
SET_MALE_FACE = 1
SET_FEMALE_FACE = 2
SET_EYECOLOR = 3
SET_HAIR_MALE = 4
SET_HAIR_FEMALE = 5
SET_FACIAL_HAIR = 6
SET_HAIR_COLOR = 7
SET_CQC = 8

C_SET_ID = 0
C_COSMETIC_VALUE = 1

R_LENGTH = C_COSMETIC_VALUE+1

data = [
    0, cosmetics.GENDER_FEMALE,
    0, cosmetics.GENDER_MALE,
    
    1, cosmetics.FACE_KAMY,
    1, cosmetics.FACE_ARMAAN,
    1, cosmetics.FACE_DANIEL,
    1, cosmetics.FACE_DWIGHT_TAYLOR,
    1, cosmetics.FACE_FIXIT,
    1, cosmetics.FACE_GENERIC,
    1, cosmetics.FACE_JOSHUA,
    1, cosmetics.FACE_KUNAL,
    1, cosmetics.FACE_LEON,
    1, cosmetics.FACE_PAUL_DIXON,
    1, cosmetics.FACE_SAMMY,
    1, cosmetics.FACE_VASILY,

    2, cosmetics.FACE_AOIFE,
    2, cosmetics.FACE_BERTHA,
    2, cosmetics.FACE_BETH,
    2, cosmetics.FACE_CHERYL,
    2, cosmetics.FACE_FURY,
    2, cosmetics.FACE_JANIE,
    2, cosmetics.FACE_JUSTINE,
    2, cosmetics.FACE_KERRY,
    2, cosmetics.FACE_LAURA,
    2, cosmetics.FACE_LEAH,
    2, cosmetics.FACE_LYNN,
    2, cosmetics.FACE_MARY_ANN,

    3, cosmetics.EYECOLOR_BLACK,
    3, cosmetics.EYECOLOR_BLUE,
    3, cosmetics.EYECOLOR_LIGHT_BROWN,

    4, cosmetics.HAIR_NONE,
    4, cosmetics.HAIR_CREW_CUT,
    4, cosmetics.HAIR_POMPADOUR,
    4, cosmetics.HAIR_PONYTAIL,
    4, cosmetics.HAIR_SHAGGY,
    4, cosmetics.HAIR_SHORT_A,
    4, cosmetics.HAIR_SHORT_C,
    4, cosmetics.HAIR_UNDERCUT,

    5, cosmetics.HAIR_PONYTAIL,
    5, cosmetics.HAIR_SHAGGY,
    5, cosmetics.HAIR_BUN,
    5, cosmetics.HAIR_SHORT_C,

    6, cosmetics.FACIAL_HAIR_NONE,
    6, cosmetics.FACIAL_HAIR_LIGHT_STUBBLE,
    6, cosmetics.FACIAL_HAIR_MEDIUM_STUBBLE,
    6, cosmetics.FACIAL_HAIR_MUSTACHE_A,
    6, cosmetics.FACIAL_HAIR_MUSTACHE_B,
    6, cosmetics.FACIAL_HAIR_MUSTACHE_C,
    6, cosmetics.FACIAL_HAIR_MUSTACHE_D,

    7, cosmetics.HAIR_COLOR_DARK,
    7, cosmetics.HAIR_COLOR_BROWN,
    
    8, cosmetics.CQC_LMF_II,
    8, cosmetics.CQC_UTILITY
]