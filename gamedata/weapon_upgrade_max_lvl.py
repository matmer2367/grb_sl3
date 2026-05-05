from . import weapon_types

C_WEAPON_TYPE_ID = 0
C_MAX_ASSAULT_LVL = 1
C_MAX_ACCURACY_LVL = 2
C_MAX_STEALTH_LVL = 3
R_LENGTH = C_MAX_STEALTH_LVL+1

data = [
    weapon_types.HDG, 1, 1, 1,
    weapon_types.ASR, 5, 5, 1,
    weapon_types.DMR, 3, 6, 1,
    weapon_types.LMG, 2, 3, 1,
    weapon_types.SMG, 4, 6, 1,
    weapon_types.SNR, 5, 6, 1,
    weapon_types.STG, 2, 3, 1,
    weapon_types.GRL, 2, 3, 1
]
