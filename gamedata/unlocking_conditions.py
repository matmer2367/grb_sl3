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

NOTEAM_1 = 19
NOTEAM_2 = 20
NOTEAM_3 = 21
NOTEAM_4 = 22
NOTEAM_5 = 23
NOTEAM_6 = 24
NOTEAM_7 = 25

NOTEAM_MED_1 = 27
NOTEAM_MED_2 = 28
NOTEAM_MED_3 = 29
NOTEAM_MED_4 = 30
NOTEAM_MED_5 = 31
NOTEAM_MED_6 = 32
NOTEAM_MED_7 = 33

NOTEAM_ENG_1 = 35
NOTEAM_ENG_2 = 36
NOTEAM_ENG_3 = 37
NOTEAM_ENG_4 = 38
NOTEAM_ENG_5 = 39
NOTEAM_ENG_6 = 40
NOTEAM_ENG_7 = 41

NOTEAM_CL_1 = 43
NOTEAM_CL_2 = 44
NOTEAM_CL_3 = 45
NOTEAM_CL_4 = 46
NOTEAM_CL_5 = 47
NOTEAM_CL_6 = 48
NOTEAM_CL_7 = 49

NOTEAM_DEF_1 = 51
NOTEAM_DEF_2 = 52
NOTEAM_DEF_3 = 53
NOTEAM_DEF_4 = 54
NOTEAM_DEF_5 = 55
NOTEAM_DEF_6 = 56
NOTEAM_DEF_7 = 57


C_REQ_SCORETYPES = 0
C_LAMBDA_FUNC = 1
C_REQUIRED_TEAM = 2 # Team to be part of required
C_ORDER_NUM = 3 # Lower order means they are checked first and overwritten by higher order nums

R_LENGTH = C_ORDER_NUM+1

data = [
    None, None, 0, 0,

    "BR", lambda BR: BR>=30, 0, 1,
    "BR", lambda BR: BR>=40, 0, 2,
    "BR", lambda BR: BR>=50, 0, 3,
    "BR", lambda BR: BR>=60, 0, 4,
    "BR", lambda BR: BR>=70, 0, 5,
    "BR", lambda BR: BR>=80, 0, 6,
    "BR", lambda BR: BR>=90, 0, 7,
    "BR", lambda BR: BR>=100, 0, 8,
    "BR", lambda BR: BR>=110, 0, 9,
    "BR", lambda BR: BR>=120, 0, 10,
    "BR", lambda BR: BR>=130, 0, 11,
    "BR", lambda BR: BR>=140, 0, 12,
    "BR", lambda BR: BR>=150, 0, 13,
    "BR", lambda BR: BR>=160, 0, 14,
    "BR", lambda BR: BR>=170, 0, 15,
    "BR", lambda BR: BR>=180, 0, 16,

    "CNTR", lambda CNTR: CNTR>=10, 0, 1,
    "CNTR", lambda CNTR: CNTR>=40, 0, 2,
    "CNTR", lambda CNTR: CNTR>=60, 0, 3,
    "CNTR", lambda CNTR: CNTR>=80, 0, 4,
    "CNTR", lambda CNTR: CNTR>=110, 0, 5,
    "CNTR", lambda CNTR: CNTR>=130, 0, 6,
    "CNTR", lambda CNTR: CNTR>=140, 0, 7,
    
    "MED", lambda MED: MED>=10, 0, 1,
    "MED", lambda MED: MED>=40, 0, 2,
    "MED", lambda MED: MED>=50, 0, 3,
    "MED", lambda MED: MED>=60, 0, 4,
    "MED", lambda MED: MED>=70, 0, 5,
    "MED", lambda MED: MED>=80, 0, 6,
    "MED", lambda MED: MED>=90, 0, 7,

    "TCH", lambda TCH: TCH>=10, 0, 1,
    "TCH", lambda TCH: TCH>=20, 0, 2,
    "TCH", lambda TCH: TCH>=30, 0, 3,
    "TCH", lambda TCH: TCH>=50, 0, 4,
    "TCH", lambda TCH: TCH>=60, 0, 5,
    "TCH", lambda TCH: TCH>=70, 0, 6,
    "TCH", lambda TCH: TCH>=90, 0, 7,

    "CL", lambda CL: CL>=10, 0, 1,
    "CL", lambda CL: CL>=20, 0, 2,
    "CL", lambda CL: CL>=40, 0, 3,
    "CL", lambda CL: CL>=50, 0, 4,
    "CL", lambda CL: CL>=70, 0, 5,
    "CL", lambda CL: CL>=90, 0, 6,
    "CL", lambda CL: CL>=100, 0, 7,

    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=200, 0, 1,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=400, 0, 2,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=500, 0, 3,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=600, 0, 4,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=700, 0, 5,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=900, 0, 6,
    "CNTR,CL", lambda CNTR,CL: CNTR+CL>=1100, 0, 7,
]