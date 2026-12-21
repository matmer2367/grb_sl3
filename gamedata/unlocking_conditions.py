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
ECHELON_COUNTERMEASURE_UPGRADES_LEN = 2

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

# ADJUST: ratio MLK/CV needed for each world level
# (the more civil the player gets, the less MLK counts)
MLK_WORLD_LVL_1_MIN = 0.05
MLK_WORLD_LVL_2_MIN = 0.10
MLK_WORLD_LVL_3_MIN = 0.20
MLK_WORLD_LVL_4_MIN = 0.30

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

    # WORLD PARAMS REBELS
    "CV,BR", lambda CV,BR: CV>=500 and (CV/BR>=5 if BR>0 else True), None, 7,
    "CV,BR", lambda CV,BR: CV>=1000 and (CV/BR>=10 if BR>0 else True), None, 8,
    "CV,BR", lambda CV,BR: CV>=1500 and (CV/BR>=15 if BR>0 else True), None, 9,
    
    # WORLD PARAMS SKELL
    "CV,BR", lambda CV,BR: BR>=0.2 and (BR/CV>=0.2 if CV>0 else True), None, 10,
    "CV,BR", lambda CV,BR: BR>=0.5 and (BR/CV>=0.5 if CV>0 else True), None, 11,
    "CV,BR", lambda CV,BR: BR>=0.7 and (BR/CV>=0.7 if CV>0 else True), None, 12,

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

    # WORLD PARAMS MLK (Mercyless Killer) - keep these as the LAST rows
    "MLK,CV", lambda MLK,CV: MLK>0 and (MLK/CV>=MLK_WORLD_LVL_1_MIN if CV>0 else True), None, 26,
    "MLK,CV", lambda MLK,CV: MLK>0 and (MLK/CV>=MLK_WORLD_LVL_2_MIN if CV>0 else True), None, 27,
    "MLK,CV", lambda MLK,CV: MLK>0 and (MLK/CV>=MLK_WORLD_LVL_3_MIN if CV>0 else True), None, 28,
    "MLK,CV", lambda MLK,CV: MLK>0 and (MLK/CV>=MLK_WORLD_LVL_4_MIN if CV>0 else True), None, 29,

    # CHANGE MUZZLE: Echelon | Countermeasure team AND CQC (BR) AND CNTR
    "BR,CV,CNTR", lambda BR,CV,CNTR: BR>=100 and (BR/CV>=1/6 if CV>0 else True) and CNTR>=2500, teams.ECHELON_COUNTERMEASURE, 104,
]

assert MLK_WORLD_LVL_1 == data.__len__() // R_LENGTH - 5, "MLK condition ids do not match their position in data"
assert MUZZLE_SWITCH_UNLOCK == data.__len__() // R_LENGTH - 1, "MUZZLE_SWITCH_UNLOCK id does not match its position in data"