BASE = 0

BR_0 = 1
BR_1 = 2
BR_2 = 3
BR_3 = 4
BR_4 = 5
BR_5 = 6
BR_6 = 7
BR_7 = 8
BR_8 = 9
BR_9 = 10
BR_10 = 11
BR_11 = 12
BR_12 = 13
BR_13 = 14
BR_14 = 15
BR_15 = 16
BR_16 = 17

NOTEAM_1 = 18
NOTEAM_2 = 19
NOTEAM_3 = 20
NOTEAM_4 = 21
NOTEAM_5 = 22
NOTEAM_6 = 23
NOTEAM_7 = 24

NOTEAM_MED_1 = 25
NOTEAM_MED_2 = 26
NOTEAM_MED_3 = 27
NOTEAM_MED_4 = 28
NOTEAM_MED_5 = 29
NOTEAM_MED_6 = 30
NOTEAM_MED_7 = 31

NOTEAM_ENG_1 = 32
NOTEAM_ENG_2 = 33
NOTEAM_ENG_3 = 34
NOTEAM_ENG_4 = 35
NOTEAM_ENG_5 = 36
NOTEAM_ENG_6 = 37
NOTEAM_ENG_7 = 38

NOTEAM_CL_1 = 39
NOTEAM_CL_2 = 40
NOTEAM_CL_3 = 41
NOTEAM_CL_4 = 42
NOTEAM_CL_5 = 43
NOTEAM_CL_6 = 44
NOTEAM_CL_7 = 45

NOTEAM_DEF_1 = 46
NOTEAM_DEF_2 = 47
NOTEAM_DEF_3 = 48
NOTEAM_DEF_4 = 49
NOTEAM_DEF_5 = 50
NOTEAM_DEF_6 = 51
NOTEAM_DEF_7 = 52

NO_BUY_BR_BLOCK = 53

WORLD_PARAMS_LVL_1_REBELLS = 54
WORLD_PARAMS_LVL_2_REBELLS = 55
WORLD_PARAMS_LVL_3_REBELLS = 56

WORLD_PARAMS_LVL_1_SKELL = 57
WORLD_PARAMS_LVL_2_SKELL = 58
WORLD_PARAMS_LVL_3_SKELL = 59


C_REQ_SCORETYPES = 0
C_LAMBDA_FUNC = 1
C_REQUIRED_TEAM = 2 # Team to be part of required
C_ORDER_NUM = 3 # Lower order means they are checked first and overwritten by higher order nums

R_LENGTH = C_ORDER_NUM+1

data = [
    None, None, None, 0,

    "BR", lambda BR: BR>=30, None, 1,
    "BR", lambda BR: BR>=40, None, 2,
    "BR", lambda BR: BR>=50, None, 3,
    "BR", lambda BR: BR>=60, None, 4,
    "BR", lambda BR: BR>=70, None, 5,
    "BR", lambda BR: BR>=80, None, 6,
    "BR", lambda BR: BR>=90, None, 7,
    "BR", lambda BR: BR>=100, None, 8,
    "BR", lambda BR: BR>=110, None, 9,
    "BR", lambda BR: BR>=120, None, 10,
    "BR", lambda BR: BR>=130, None, 11,
    "BR", lambda BR: BR>=140, None, 12,
    "BR", lambda BR: BR>=150, None, 13,
    "BR", lambda BR: BR>=160, None, 14,
    "BR", lambda BR: BR>=170, None, 15,
    "BR", lambda BR: BR>=180, None, 16,
    "BR", lambda BR: BR>=240, None, 17,

    "CNTR", lambda CNTR: CNTR>=10, None, 1,
    "CNTR", lambda CNTR: CNTR>=40, None, 2,
    "CNTR", lambda CNTR: CNTR>=60, None, 3,
    "CNTR", lambda CNTR: CNTR>=80, None, 4,
    "CNTR", lambda CNTR: CNTR>=110, None, 5,
    "CNTR", lambda CNTR: CNTR>=130, None, 6,
    "CNTR", lambda CNTR: CNTR>=140, None, 7,
    
    "MED", lambda MED: MED>=10, None, 1,
    "MED", lambda MED: MED>=40, None, 2,
    "MED", lambda MED: MED>=50, None, 3,
    "MED", lambda MED: MED>=60, None, 4,
    "MED", lambda MED: MED>=70, None, 5,
    "MED", lambda MED: MED>=80, None, 6,
    "MED", lambda MED: MED>=90, None, 7,

    "TCH", lambda TCH: TCH>=10, None, 1,
    "TCH", lambda TCH: TCH>=20, None, 2,
    "TCH", lambda TCH: TCH>=30, None, 3,
    "TCH", lambda TCH: TCH>=50, None, 4,
    "TCH", lambda TCH: TCH>=60, None, 5,
    "TCH", lambda TCH: TCH>=70, None, 6,
    "TCH", lambda TCH: TCH>=90, None, 7,

    "CL", lambda CL: CL>=10, None, 1,
    "CL", lambda CL: CL>=20, None, 2,
    "CL", lambda CL: CL>=40, None, 3,
    "CL", lambda CL: CL>=50, None, 4,
    "CL", lambda CL: CL>=70, None, 5,
    "CL", lambda CL: CL>=90, None, 6,
    "CL", lambda CL: CL>=100, None, 7,

    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=200, None, 1,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=400, None, 2,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=500, None, 3,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=600, None, 4,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=700, None, 5,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=900, None, 6,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=1100, None, 7,

    "CV,BR", lambda CV,BR: BR/CV<5/1 if CV>0 else False, None, 99999,

    "CV,BR", lambda CV,BR: CV/BR>=500 if BR>0 else False, None, 1,
    "CV,BR", lambda CV,BR: CV/BR>=1000 if BR>0 else False, None, 2,
    "CV,BR", lambda CV,BR: CV/BR>=1500 if BR>0 else False, None, 3,
    
    "CV,BR", lambda CV,BR: BR/CV>=500 if CV>0 else False, None, 4,
    "CV,BR", lambda CV,BR: BR/CV>=1000 if CV>0 else False, None, 5,
    "CV,BR", lambda CV,BR: BR/CV>=1500 if CV>0 else False, None, 6
    
]