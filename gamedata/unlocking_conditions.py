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

POLICE_SCOUT_BASE = 23
REBELLION_ASSAULT_BASE = 24
SCOUT_ENGINEERS_BASE = 25
TEAM_ECHELON_BASE = 26
ECHELON_COUNTERMEASURE_BASE = 27
GOVERNMENT_AGENCY_BASE = 28

OPERATION_MODE_ON_NT = 29

TRAINING_UPGRADE_0 = 30
TRAINING_UPGRADE_1 = 31
TRAINING_UPGRADE_2 = 32
TRAINING_UPGRADE_3 = 33
TRAINING_UPGRADE_4 = 34
TRAINING_UPGRADE_5 = 35
TRAINING_UPGRADE_6 = 36
TRAINING_UPGRADE_7 = 37
TRAINING_UPGRADE_8 = 38
TRAINING_UPGRADE_9 = 39
TRAINING_UPGRADE_10 = 40
TRAINING_UPGRADE_11 = 41
TRAINING_UPGRADE_12 = 42
TRAINING_UPGRADE_13 = 43

POLICE_SCOUT_UPGRADES_I_START = 44
POLICE_SCOUT_UPGRADES_LEN = 0

REBELLION_ASSAULT_UPGRADES_I_START = POLICE_SCOUT_UPGRADES_I_START+POLICE_SCOUT_UPGRADES_LEN
REBELLION_ASSAULT_UPGRADES_LEN = 2

SCOUT_ENGINEERS_UPGRADES_I_START = REBELLION_ASSAULT_UPGRADES_I_START+REBELLION_ASSAULT_UPGRADES_LEN
SCOUT_ENGINEERS_UPGRADES_LEN = 1

TEAM_ECHELON_UPGRADES_I_START = SCOUT_ENGINEERS_UPGRADES_I_START+SCOUT_ENGINEERS_UPGRADES_LEN
TEAM_ECHELON_UPGRADES_LEN = 0

ECHELON_COUNTERMEASURE_UPGRADES_I_START = TEAM_ECHELON_UPGRADES_I_START+TEAM_ECHELON_UPGRADES_LEN
ECHELON_COUNTERMEASURE_UPGRADES_LEN = 2

GOVERNMENT_AGENCY_UPGRADES_I_START = ECHELON_COUNTERMEASURE_UPGRADES_I_START+ECHELON_COUNTERMEASURE_UPGRADES_LEN
GOVERNMENT_AGENCY_UPGRADES_LEN = 0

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
    "BR,CV", lambda BR,CV: BR>=10 and (BR/CV>=2 if CV>0 else True), None, 2,
    "BR,CV", lambda BR,CV: BR>=30 and (BR/CV>=3 if CV>0 else True), None, 3,
    "BR,CV", lambda BR,CV: BR>=50 and (BR/CV>=4 if CV>0 else True), None, 4,
    "BR,CV", lambda BR,CV: BR>=70 and (BR/CV>=5 if CV>0 else True), None, 5,
    "BR,CV", lambda BR,CV: BR>=100 and (BR/CV>=6 if CV>0 else True), None, 6,

    # CQC BR
    "BR,CV", lambda BR,CV: BR>=100 and (BR/CV>=6 if CV>0 else True), None, 6,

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
    "MED", lambda MED: MED>=20000, None, 19,

    # NT AS C
    "AS", lambda AS: AS>=20000, None, 20,

    # TEAMS
    None, None, teams.POLICE_SCOUT, 100,
    None, None, teams.REBELLION_ASSAULT, 100,
    None, None, teams.SCOUT_ENGINEERS, 100,
    None, None, teams.TEAM_ECHELON, 100,
    None, None, teams.ECHELON_COUNTERMEASURE, 100,
    None, None, teams.GOVERNMENT_AGENCY, 100,

    "omo", lambda OMO: OMO>0, None, 50,

    "tu0", lambda TU0: TU0>0, None, 51,
    "tu1", lambda TU1: TU1>0, None, 52,
    "tu2", lambda TU2: TU2>0, None, 53,
    "tu3", lambda TU3: TU3>0, None, 54,
    "tu4", lambda TU4: TU4>0, None, 55,
    "tu5", lambda TU5: TU5>0, None, 56,
    "tu6", lambda TU6: TU6>0, None, 57,
    "tu7", lambda TU7: TU7>0, None, 58,
    "tu8", lambda TU8: TU8>0, None, 59,
    "tu9", lambda TU9: TU9>0, None, 60,
    "tu10", lambda TU10: TU10>0, None, 61,
    "tu11", lambda TU11: TU11>0, None, 62,
    "tu12", lambda TU12: TU12>0, None, 63,
    "tu13", lambda TU13: TU13>0, None, 64,

    # Rebelleion Assault Upgrades
    "CNTR", lambda CNTR: CNTR>=2500, teams.REBELLION_ASSAULT, 101,
    "CNTR", lambda CNTR: CNTR>=2500, teams.REBELLION_ASSAULT, 102,

    # Scout Engineers upgrades
    "TCH", lambda TCH: TCH>=1500, teams.SCOUT_ENGINEERS, 101,

    # Echelon Countermeasure upgrades
    "CL", lambda CL: CL>=3500, teams.ECHELON_COUNTERMEASURE, 101,
    "CL", lambda CL: CL>=4500, teams.ECHELON_COUNTERMEASURE, 102
]