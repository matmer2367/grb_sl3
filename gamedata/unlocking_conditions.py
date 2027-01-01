from . import teams


BASE = 0
BASIC_1 = 1

BR_0 = 2
BR_1 = 3
BR_2 = 4
BR_3 = 5
BR_4 = 6

CQC_BR = 7

NO_BUY_BR_BLOCK = 8

WORLD_PARAMS_LVL_1_REBELLS = 9
WORLD_PARAMS_LVL_2_REBELLS = 10
WORLD_PARAMS_LVL_3_REBELLS = 11

WORLD_PARAMS_LVL_1_SKELL = 12
WORLD_PARAMS_LVL_2_SKELL = 13
WORLD_PARAMS_LVL_3_SKELL = 14

NT_CL_T1 = 15
NT_CL_T2 = 16

NT_CL_V1 = 17

NT_CL_P1 = 18

NT_IBP_CNTR_1 = 19
NT_IBP_CNTR_2 = 20

NT_H_MED_1 = 21

NT_AS_C1 = 22

NT_MINIMAP_UNLOCK = 23
NT_NIGHTVISION_UNLOCK = 24
NT_DETECTION_WARNING_UNLOCK = 25
NT_OPT_CAMO_UNLOCK = 26
NT_DRONE_UNLOCK = 27

POLICE_SCOUT_BASE = NT_DRONE_UNLOCK+1
REBELLION_ASSAULT_BASE = POLICE_SCOUT_BASE+1
SCOUT_ENGINEERS_BASE = REBELLION_ASSAULT_BASE+1
TEAM_ECHELON_BASE = SCOUT_ENGINEERS_BASE+1
ECHELON_COUNTERMEASURE_BASE = TEAM_ECHELON_BASE+1
GOVERNMENT_AGENCY_BASE = ECHELON_COUNTERMEASURE_BASE+1

POLICE_SCOUT_UPGRADES_I_START = GOVERNMENT_AGENCY_BASE+1
POLICE_SCOUT_UPGRADES_LEN = 0

REBELLION_ASSAULT_UPGRADES_I_START = POLICE_SCOUT_UPGRADES_I_START+POLICE_SCOUT_UPGRADES_LEN
REBELLION_ASSAULT_UPGRADES_LEN = 5

SCOUT_ENGINEERS_UPGRADES_I_START = REBELLION_ASSAULT_UPGRADES_I_START+REBELLION_ASSAULT_UPGRADES_LEN
SCOUT_ENGINEERS_UPGRADES_LEN = 2

TEAM_ECHELON_UPGRADES_I_START = SCOUT_ENGINEERS_UPGRADES_I_START+SCOUT_ENGINEERS_UPGRADES_LEN
TEAM_ECHELON_UPGRADES_LEN = 1

ECHELON_COUNTERMEASURE_UPGRADES_I_START = TEAM_ECHELON_UPGRADES_I_START+TEAM_ECHELON_UPGRADES_LEN
ECHELON_COUNTERMEASURE_UPGRADES_LEN = 3

GOVERNMENT_AGENCY_UPGRADES_I_START = ECHELON_COUNTERMEASURE_UPGRADES_I_START+ECHELON_COUNTERMEASURE_UPGRADES_LEN
GOVERNMENT_AGENCY_UPGRADES_LEN = 1

# MLK (Mercyless Killer): makes the WORLD harder (world parameters), never touches jobs.
# These rows are at the END of data. Do not insert rows in front of them: saved unlocking tables
# refer to condition ids by position. (checked by the assert at the bottom)
MLK_WORLD_LVL_1 = 46
MLK_WORLD_LVL_2 = 47
MLK_WORLD_LVL_3 = 48
MLK_WORLD_LVL_4 = 49

# Change muzzle (switch suppressor): team Echelon | Countermeasure AND CQC (BR) AND CNTR.
# Also at the END (after the MLK rows), so no existing condition id moves.
MUZZLE_SWITCH_UNLOCK = 50

# Technology cloud (minimap detection cloud): team Rebellion | Engineers AND TCH >= 7500 AND TCH/CV >= 49/20.
# Guard AS > 0: no reward right after a death (AS is reset). Appended after MUZZLE_SWITCH_UNLOCK.
TECH_ENGINEERS_CLOUD_UNLOCK = 51

# Ammo loss on reload OFF (upgrade): no ammo lost when reloading once CV and MLK are both high enough.
# Appended after TECH_ENGINEERS_CLOUD_UNLOCK, so no existing condition id moves.
AMMO_LOSS_OFF_UNLOCK = 52
AMMO_LOSS_OFF_CV_MIN = 1000   # PLACEHOLDER: CV threshold, tune here
AMMO_LOSS_OFF_MLK_MIN = 300   # PLACEHOLDER: MLK threshold, tune here

# ADJUST: ratio MLK/CV needed for each world level
# (the more civil the player gets, the less MLK counts)
# Heal upgrades (one per job). Team-bound: only checked while that team is the current job, so
# syringes and original regen can never be active at the same time. Appended at the END (ids 53-56).
POLICE_SYRINGE_HEAL_UNLOCK = 53               # Police | Scout: syringes heal injuries
TEAM_ECHELON_ORIGINAL_REGEN_UNLOCK = 54       # Team Echelon: original health regeneration
COUNTERMEASURE_PARTIAL_REGEN_UNLOCK = 55      # Echelon | Countermeasure: partial health regeneration
REBELLION_PARTIAL_REGEN_UNLOCK = 56           # Rebellion | Assault: partial health regeneration

# Squad phase (see gamedata/squads.py): bound to the CURRENT SQUAD like the team rows are bound to the team.
# Appended at the END (ids 57-60), so no existing condition id moves. Order 100 beats the base (0).
SQUAD_SHADOW_CELL = 57
SQUAD_GHOST_COURIERS = 58
SQUAD_SILENT_ARCHIVE = 59
SQUAD_NIGHT_HARVEST = 60
REQUIRED_SQUAD = {   # condition id -> squad id (gamedata/squads.py), checked in functions.unlock_condition_is_met
    SQUAD_SHADOW_CELL: 0,
    SQUAD_GHOST_COURIERS: 1,
    SQUAD_SILENT_ARCHIVE: 2,
    SQUAD_NIGHT_HARVEST: 3,
}

# Squad phase, easier melee keys (ids 61-62): active in the squad phase only. Both hang on BR.
# Close combat is always a knife fight (brutal) and grab enemies only works together with it, so both keys
# always come together and share the same BR threshold.
SQUAD_CLOSE_COMBAT_UNLOCK = 61     # BR >= 100
SQUAD_GRAB_ENEMIES_UNLOCK = 62     # BR >= 100
SQUAD_PHASE_ONLY = [SQUAD_CLOSE_COMBAT_UNLOCK, SQUAD_GRAB_ENEMIES_UNLOCK]
REBEL_CLOSE_COMBAT_UNLOCK = 63     # active while playing the rebel civilian
REBEL_GRAB_ENEMIES_UNLOCK = 64     # active while playing the rebel civilian
REBEL_DRONE_UNLOCK = 65            # rebel story act 2 (network): drone
REBEL_NIGHTVISION_UNLOCK = 66      # rebel story act 2 (network): night vision
# NoTeam exile (ids 67-68): permanent flag localdata.exiled, set by the one-time pre-raid exile. Appended at the END.
# Both are NoTeam only; the flag itself is checked in functions.unlock_condition_is_met.
NT_EXILED = 67        # NoTeam AND exiled before (also after leaving the exile)
NT_NOT_EXILED = 68    # NoTeam AND never exiled
# Exile clothing stages 1-4: CL counted from the CL reset to 0 at the exile (NoTeam AND exiled)
NT_EXILE_CL_1 = 69
NT_EXILE_CL_2 = 70
NT_EXILE_CL_3 = 71
NT_EXILE_CL_4 = 72
NT_EXILE_CLOTHING_STAGES = [NT_EXILE_CL_1, NT_EXILE_CL_2, NT_EXILE_CL_3, NT_EXILE_CL_4]
# Squad progression (ids 73-105, appended at the END): the longer a squad stays on the island (localdata.squad_reports =
# survived reports in the squad phase, reset when the squad dies / a new one is joined) the more it adapts to it.
# Stages I / II / III = SQUAD_STAGE_REPORTS. Orders 101-103 beat the squad base rows (100).
SQUAD_SALT_WARDENS = 73
SQUAD_DRIFTWOOD_CELL = 74
REQUIRED_SQUAD[SQUAD_SALT_WARDENS] = 4
REQUIRED_SQUAD[SQUAD_DRIFTWOOD_CELL] = 5
SQUAD_STAGE_REPORTS = [10, 20, 35]
SQUAD_ANY_STAGE_1 = 75          # any squad (fixed or generated), stage I
SQUAD_ANY_STAGE_2 = 76
SQUAD_ANY_STAGE_3 = 77
SQUAD_STAGE_FIRST = 78          # 78 + squad_id*3 + (stage-1) for the 6 fixed squads (ids 78-95)
SQUAD_GATE_FIRST = 96           # 96 + squad_id: stage III AND CNTR/CL/TCH score gate for the strongest weapons (ids 96-101)
SQUAD_GATE_CNTR = 20000
SQUAD_GATE_CL = 5000
SQUAD_GATE_TCH = 14000
SQUAD_SPECIAL_ABILITIES_UNLOCK = 102   # squad phase, TCH >= 14000
SQUAD_GEN_STAGE_1 = 103         # generated squads (id >= squads.BASE_ROWS), stage I-III (ids 103-105)
SQUAD_GEN_STAGE_2 = 104
SQUAD_GEN_STAGE_3 = 105
SQUAD_PHASE_ONLY.append(SQUAD_SPECIAL_ABILITIES_UNLOCK)
# condition id -> (squad id, None = any squad, -1 = generated squads only ; min survived reports), see functions.unlock_condition_is_met
SQUAD_STAGE_REQUIRED = {
    SQUAD_ANY_STAGE_1: (None, SQUAD_STAGE_REPORTS[0]), SQUAD_ANY_STAGE_2: (None, SQUAD_STAGE_REPORTS[1]), SQUAD_ANY_STAGE_3: (None, SQUAD_STAGE_REPORTS[2]),
    SQUAD_GEN_STAGE_1: (-1, SQUAD_STAGE_REPORTS[0]), SQUAD_GEN_STAGE_2: (-1, SQUAD_STAGE_REPORTS[1]), SQUAD_GEN_STAGE_3: (-1, SQUAD_STAGE_REPORTS[2]),
}
for _sq in range(6):
    for _st in range(3):
        SQUAD_STAGE_REQUIRED[SQUAD_STAGE_FIRST + _sq*3 + _st] = (_sq, SQUAD_STAGE_REPORTS[_st])
    SQUAD_STAGE_REQUIRED[SQUAD_GATE_FIRST + _sq] = (_sq, SQUAD_STAGE_REPORTS[2])

def squad_stage(squad_id: int, stage: int) -> int:
    '''Condition id of stage 1-3 of a fixed squad.'''
    return SQUAD_STAGE_FIRST + squad_id*3 + (stage-1)

def squad_gate(squad_id: int) -> int:
    '''Condition id: stage III of that squad AND the CNTR/CL/TCH score gate.'''
    return SQUAD_GATE_FIRST + squad_id

# the normal NoTeam clothing progression ends for good with the exile
NT_CLOTHING_CONDITIONS = [NT_CL_T1, NT_CL_T2, NT_CL_V1, NT_CL_P1]
EXILE_ONLY = [NT_EXILED] + NT_EXILE_CLOTHING_STAGES
NOT_EXILED_ONLY = [NT_NOT_EXILED]
REBEL_ONLY = [REBEL_CLOSE_COMBAT_UNLOCK, REBEL_GRAB_ENEMIES_UNLOCK]
REBEL_NETWORK_ONLY = [REBEL_DRONE_UNLOCK, REBEL_NIGHTVISION_UNLOCK]   # rebel with act 2 done

# "Item owned" condition: a condition id listed here is only met while the player ticked ALL listed items in
# [OWNED ITEMS] (= unlocked in the game). Checked on top of team/score, so a row can be unlocked by the game AND the tool.
# Entries: ("w", weapon id) or ("c", slot_id*10000+value). Example: SOME_COND_ID: [("w", 64), ("c", 140260)]
REQUIRED_OWNED = {}

# conditions the player has to tick in the checklist ("reached in the game"): features, teams and upgrades.
# Pure score states (BR/world levels/MLK, squads) are not gated.
def is_story_gated(cond_id: int) -> bool:
    return 15 <= cond_id <= 45 or 50 <= cond_id <= 56 or 61 <= cond_id <= 66

MLK_WORLD_LVL_1_MIN = 0.05
MLK_WORLD_LVL_2_MIN = 0.10
MLK_WORLD_LVL_3_MIN = 0.20
MLK_WORLD_LVL_4_MIN = 0.30

# World parameter levels: ONE table for thresholds. (kind, min score, min ratio)
#   rebels: CV >= min and CV/BR >= ratio     skell: BR >= min and BR/CV >= ratio     killer: MLK > 0 and MLK/CV >= ratio
# A level that is active is held until the scores fall below WORLD_HOLD_FACTOR of its thresholds (hysteresis:
# every world change costs the player leave biwak, log out, restart profile).
WORLD_HOLD_FACTOR = 0.8
WORLD_LEVEL_TABLE = {
    WORLD_PARAMS_LVL_1_REBELLS: ("rebels", 500, 5),
    WORLD_PARAMS_LVL_2_REBELLS: ("rebels", 1000, 10),
    WORLD_PARAMS_LVL_3_REBELLS: ("rebels", 1500, 15),
    WORLD_PARAMS_LVL_1_SKELL: ("skell", 10, 1/6),
    WORLD_PARAMS_LVL_2_SKELL: ("skell", 30, 1/2),
    WORLD_PARAMS_LVL_3_SKELL: ("skell", 50, 1),
    MLK_WORLD_LVL_1: ("killer", 0, MLK_WORLD_LVL_1_MIN),
    MLK_WORLD_LVL_2: ("killer", 0, MLK_WORLD_LVL_2_MIN),
    MLK_WORLD_LVL_3: ("killer", 0, MLK_WORLD_LVL_3_MIN),
    MLK_WORLD_LVL_4: ("killer", 0, MLK_WORLD_LVL_4_MIN),
}
WORLD_TRACK_OF = {"rebels": "REBELS", "skell": "SKELL", "killer": "KILLER"}

def _world_condition(cond_id: int, factor: float = 1.0):
    '''(score types, lambda) of a world level, thresholds scaled by factor (1.0 = strict, <1 = hold check).'''
    kind, mn, ratio = WORLD_LEVEL_TABLE[cond_id]
    mn, ratio = mn*factor, ratio*factor
    if kind == "rebels":
        return "CV,BR", lambda CV,BR: CV>=mn and (CV/BR>=ratio if BR>0 else True)
    if kind == "skell":
        return "CV,BR", lambda CV,BR: BR>=mn and (BR/CV>=ratio if CV>0 else True)
    return "MLK,CV", lambda MLK,CV: MLK>0 and (MLK/CV>=ratio if CV>0 else True)

def _world_row(cond_id: int, order_num: int):
    types, func = _world_condition(cond_id)
    return types, func, None, order_num

C_REQ_SCORETYPES = 0
C_LAMBDA_FUNC = 1
C_REQUIRED_TEAM = 2 # Team to be part of required
C_ORDER_NUM = 3 # Lower order means they are checked first and overwritten by higher order nums

R_LENGTH = C_ORDER_NUM+1

data = [
    # BASICS
    None, None, None, 0,
    None, None, None, 1,

    # BR
    "BR,CV", lambda BR,CV: BR>=10 and (BR/CV>=1/6 if CV>0 else True), None, 2,
    "BR,CV", lambda BR,CV: BR>=30 and (BR/CV>=1/2 if CV>0 else True), None, 3,
    "BR,CV", lambda BR,CV: BR>=50 and (BR/CV>=1 if CV>0 else True), None, 4,
    "BR,CV", lambda BR,CV: BR>=70 and (BR/CV>=5/2 if CV>0 else True), None, 5,
    "BR,CV", lambda BR,CV: BR>=100 and (BR/CV>=16/5 if CV>0 else True), None, 6,

    # CQC BR
    "BR,CV", lambda BR,CV: BR>=100 and (BR/CV>=1/6 if CV>0 else True), None, 7,

    # NO_BUY_BR_BLOCK
    "CV,BR", lambda CV,BR: BR/CV>1.3/1 if CV>0 else True, None, 99999,

    # WORLD PARAMS REBELS (thresholds: WORLD_LEVEL_TABLE)
    *_world_row(WORLD_PARAMS_LVL_1_REBELLS, 7),
    *_world_row(WORLD_PARAMS_LVL_2_REBELLS, 8),
    *_world_row(WORLD_PARAMS_LVL_3_REBELLS, 9),

    # WORLD PARAMS SKELL
    *_world_row(WORLD_PARAMS_LVL_1_SKELL, 10),
    *_world_row(WORLD_PARAMS_LVL_2_SKELL, 11),
    *_world_row(WORLD_PARAMS_LVL_3_SKELL, 12),

    # NT CL T
    "CL", lambda CL: CL>=500, None, 13,
    "CL", lambda CL: CL>=1500, None, 14,

    # NT CL V
    "CL", lambda CL: CL>=2000, None, 15,

    # NT CL P
    "CL", lambda CL: CL>=800, None, 16,
    
    # NT IBP CNTR
    "CNTR", lambda CNTR: CNTR>=5000, None, 17,
    "CNTR", lambda CNTR: CNTR>=15000, None, 18,

    # NT H MED
    "MED", lambda MED: MED>=2000, None, 19,

    # NT AS C
    "AS", lambda AS: AS>=20000, None, 20,

    # NT MINIMAP UNLOCK
    "TCH,CV", lambda TCH,CV: TCH>=500 and TCH/CV>=3/5 if TCH>0 and CV>0 else False, None, 23,

    # NT NIGHTVISION UNLOCK
    "TCH,CV", lambda TCH,CV: TCH>=500 and TCH/CV>1/5 if TCH>0 and CV>0 else False, None, 22,

    # NT DETECTION WARNING UNLOCK
    "TCH,CV", lambda TCH,CV: TCH>=150 and TCH/CV>=6/5 if TCH>0 and CV>0 else False, None, 21,

    # NT OPT CAMO UNLOCK
    "TCH,CV", lambda TCH,CV: TCH>=15000 and TCH/CV>=2/5 if TCH>0 and CV>0 else False, None, 24,

    # NT DRONE UNLOCK
    "TCH,CV", lambda TCH,CV: TCH>150 and TCH/CV>=1/20 if TCH>0 and CV>0 else False, None, 25,

    # TEAMS
    None, None, teams.POLICE_SCOUT, 100,
    None, None, teams.REBELLION_ASSAULT, 100,
    None, None, teams.SCOUT_ENGINEERS, 100,
    None, None, teams.TEAM_ECHELON, 100,
    None, None, teams.ECHELON_COUNTERMEASURE, 100,
    None, None, teams.GOVERNMENT_AGENCY, 100,

    # Police Scout Upgrades
    # /

    # Rebellion Assault Upgrades
    "CNTR", lambda CNTR: CNTR>=500, teams.REBELLION_ASSAULT, 101,
    "CNTR", lambda CNTR: CNTR>=2500, teams.REBELLION_ASSAULT, 101,
    "CNTR", lambda CNTR: CNTR>=2500, teams.REBELLION_ASSAULT, 102,
    "CL", lambda CL: CL>=350, teams.REBELLION_ASSAULT, 102,
    "CNTR,CV", lambda CNTR,CV: CNTR/CV>=4/5 if CNTR>0 and CV>0 else False, teams.REBELLION_ASSAULT, 103,

    # Scout Engineers upgrades
    "TCH", lambda TCH: TCH>=1500, teams.SCOUT_ENGINEERS, 101,
    "TCH,CV", lambda TCH,CV: TCH/CV>=9/5 if TCH>0 and CV>0 else False, teams.SCOUT_ENGINEERS, 102,

    # Team Echelon Upgrades
    "CNTR,CV", lambda CNTR,CV: CNTR/CV>=7/5 if CNTR>0 and CV>0 else False, teams.TEAM_ECHELON, 103,

    # Echelon Countermeasure upgrades
    "CL", lambda CL: CL>=3500, teams.ECHELON_COUNTERMEASURE, 101,
    "CL", lambda CL: CL>=4500, teams.ECHELON_COUNTERMEASURE, 102,
    "TCH,CV", lambda TCH,CV: TCH/CV>=4/5 if TCH>0 and CV>0 else False, teams.ECHELON_COUNTERMEASURE, 103,

    # Government Agency Upgrades
    "CNTR,CV", lambda CNTR,CV: CNTR/CV>=2/5 if CNTR>0 and CV>0 else False, teams.GOVERNMENT_AGENCY, 103,

    # WORLD PARAMS MLK (Mercyless Killer)
    *_world_row(MLK_WORLD_LVL_1, 26),
    *_world_row(MLK_WORLD_LVL_2, 27),
    *_world_row(MLK_WORLD_LVL_3, 28),
    *_world_row(MLK_WORLD_LVL_4, 29),

    # CHANGE MUZZLE: Echelon | Countermeasure team AND CQC (BR) AND CNTR
    "BR,CV,CNTR", lambda BR,CV,CNTR: BR>=100 and (BR/CV>=1/6 if CV>0 else True) and CNTR>=2500, teams.ECHELON_COUNTERMEASURE, 104,

    # TECH ENGINEERS CLOUD: Rebellion | Engineers team AND TCH >= 7500 AND TCH/CV >= 49/20 AND AS > 0
    "TCH,CV,AS", lambda TCH,CV,AS: TCH>=7500 and CV>0 and AS>0 and TCH/CV>=49/20, teams.SCOUT_ENGINEERS, 105,

    # AMMO LOSS OFF: CV and MLK both above their thresholds. Order 30 overrides the base ON state.
    "CV,MLK", lambda CV,MLK: CV>=AMMO_LOSS_OFF_CV_MIN and MLK>=AMMO_LOSS_OFF_MLK_MIN, None, 30,

    # HEAL UPGRADES: each one only while its team is the current job (order 101 > base 0)
    # Police | Scout: MED >= 1200 AND MED/(MLK+BR) >= 2
    "MED,MLK,BR", lambda MED,MLK,BR: MED>=1200 and (MED/(MLK+BR)>=2 if (MLK+BR)>0 else True), teams.POLICE_SCOUT, 101,
    # Team Echelon: MED >= 1000 AND AS >= 800 AND MLK >= 300 AND MLK/BR >= 1
    "MED,AS,MLK,BR", lambda MED,AS,MLK,BR: MED>=1000 and AS>=800 and MLK>=300 and (MLK/BR>=1 if BR>0 else True), teams.TEAM_ECHELON, 101,
    # Echelon | Countermeasure: CV > 0 AND CV/BR >= 5
    "CV,BR", lambda CV,BR: CV>0 and (CV/BR>=5 if BR>0 else True), teams.ECHELON_COUNTERMEASURE, 101,
    # Rebellion | Assault: CV >= 1000 AND CV/BR >= 2
    "CV,BR", lambda CV,BR: CV>=1000 and (CV/BR>=2 if BR>0 else True), teams.REBELLION_ASSAULT, 101,

    # SQUADS (squad phase): only active while that squad is the current squad
    None, None, None, 100,
    None, None, None, 100,
    None, None, None, 100,
    None, None, None, 100,

    # SQUAD PHASE MELEE KEYS (easier than CQC_BR, squad phase only)
    "BR", lambda BR: BR>=100, None, 7,   # close combat
    "BR", lambda BR: BR>=100, None, 7,   # grab enemies
    None, None, None, 7,   # rebel close combat
    None, None, None, 7,   # rebel grab enemies
    None, None, None, 7,   # rebel network: drone
    None, None, None, 7,   # rebel network: night vision

    # NT EXILE FLAG (state in localdata.exiled, evaluated in functions.unlock_condition_is_met)
    None, None, None, 31,   # exiled
    None, None, None, 31,   # not exiled
    "CL", lambda CL: CL>=100, None, 32,   # exile clothing stage 1
    "CL", lambda CL: CL>=300, None, 33,   # exile clothing stage 2
    "CL", lambda CL: CL>=600, None, 34,   # exile clothing stage 3
    "CL", lambda CL: CL>=1000, None, 35,  # exile clothing stage 4 (final)
]

WORLD_HOLD_CONDITIONS = {c: _world_condition(c, WORLD_HOLD_FACTOR) for c in WORLD_LEVEL_TABLE}

assert MLK_WORLD_LVL_1 == data.__len__() // R_LENGTH - 27, "MLK condition ids do not match their position in data"
assert MUZZLE_SWITCH_UNLOCK == data.__len__() // R_LENGTH - 23, "MUZZLE_SWITCH_UNLOCK id does not match its position in data"
assert TECH_ENGINEERS_CLOUD_UNLOCK == data.__len__() // R_LENGTH - 22, "TECH_ENGINEERS_CLOUD_UNLOCK id does not match its position in data"
assert AMMO_LOSS_OFF_UNLOCK == data.__len__() // R_LENGTH - 21, "AMMO_LOSS_OFF_UNLOCK id does not match its position in data"
assert POLICE_SYRINGE_HEAL_UNLOCK == data.__len__() // R_LENGTH - 20, "POLICE_SYRINGE_HEAL_UNLOCK id does not match its position in data"
assert TEAM_ECHELON_ORIGINAL_REGEN_UNLOCK == data.__len__() // R_LENGTH - 19, "TEAM_ECHELON_ORIGINAL_REGEN_UNLOCK id does not match its position in data"
assert COUNTERMEASURE_PARTIAL_REGEN_UNLOCK == data.__len__() // R_LENGTH - 18, "COUNTERMEASURE_PARTIAL_REGEN_UNLOCK id does not match its position in data"
assert REBELLION_PARTIAL_REGEN_UNLOCK == data.__len__() // R_LENGTH - 17, "REBELLION_PARTIAL_REGEN_UNLOCK id does not match its position in data"
assert SQUAD_NIGHT_HARVEST == data.__len__() // R_LENGTH - 13, "SQUAD condition ids do not match their position in data"
assert SQUAD_CLOSE_COMBAT_UNLOCK == data.__len__() // R_LENGTH - 12, "SQUAD_CLOSE_COMBAT_UNLOCK id does not match its position in data"
assert SQUAD_GRAB_ENEMIES_UNLOCK == data.__len__() // R_LENGTH - 11, "SQUAD_GRAB_ENEMIES_UNLOCK id does not match its position in data"
assert REBEL_CLOSE_COMBAT_UNLOCK == data.__len__() // R_LENGTH - 10, "REBEL_CLOSE_COMBAT_UNLOCK id does not match its position in data"
assert REBEL_GRAB_ENEMIES_UNLOCK == data.__len__() // R_LENGTH - 9, "REBEL_GRAB_ENEMIES_UNLOCK id does not match its position in data"
assert REBEL_DRONE_UNLOCK == data.__len__() // R_LENGTH - 8, "REBEL_DRONE_UNLOCK id does not match its position in data"
assert REBEL_NIGHTVISION_UNLOCK == data.__len__() // R_LENGTH - 7, "REBEL_NIGHTVISION_UNLOCK id does not match its position in data"
assert NT_EXILED == data.__len__() // R_LENGTH - 6, "NT_EXILED id does not match its position in data"
assert NT_NOT_EXILED == data.__len__() // R_LENGTH - 5, "NT_NOT_EXILED id does not match its position in data"

# squad progression rows (ids 73-105), appended after the older asserts so those stay untouched
_SQUAD_STAGE_ROWS = [
    None, None, None, 100,   # 73 Salt Wardens
    None, None, None, 100,   # 74 Driftwood Cell
    None, None, None, 101,   # 75-77 any squad: stage I-III
    None, None, None, 102,
    None, None, None, 103,
]
for _sq in range(6):
    _SQUAD_STAGE_ROWS += [None, None, None, 101,  None, None, None, 102,  None, None, None, 103]   # 78-95
for _sq in range(6):
    _SQUAD_STAGE_ROWS += ["CNTR,CL,TCH", lambda CNTR,CL,TCH: CNTR>=SQUAD_GATE_CNTR and CL>=SQUAD_GATE_CL and TCH>=SQUAD_GATE_TCH, None, 103]   # 96-101
_SQUAD_STAGE_ROWS += [
    "TCH", lambda TCH: TCH>=14000, None, 101,   # 102 special abilities
    None, None, None, 101,   # 103-105 generated squads: stage I-III
    None, None, None, 102,
    None, None, None, 103,
]
data += _SQUAD_STAGE_ROWS
del _SQUAD_STAGE_ROWS

assert SQUAD_DRIFTWOOD_CELL == data.__len__() // R_LENGTH - 32, "SQUAD_DRIFTWOOD_CELL id does not match its position in data"
assert SQUAD_ANY_STAGE_1 == data.__len__() // R_LENGTH - 31, "SQUAD_ANY_STAGE_1 id does not match its position in data"
assert SQUAD_GATE_FIRST == data.__len__() // R_LENGTH - 10, "SQUAD_GATE_FIRST id does not match its position in data"
assert SQUAD_GEN_STAGE_3 == data.__len__() // R_LENGTH - 1, "SQUAD_GEN_STAGE_3 id does not match its position in data"
