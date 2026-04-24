BASE = 0
BASIC_1 = 1

BR_0 = 2
BR_1 = 3
BR_2 = 4
BR_3 = 5
BR_4 = 6

NO_BUY_BR_BLOCK = 7

WORLD_PARAMS_LVL_1_REBELLS = 8
WORLD_PARAMS_LVL_2_REBELLS = 9
WORLD_PARAMS_LVL_3_REBELLS = 10

WORLD_PARAMS_LVL_1_SKELL = 11
WORLD_PARAMS_LVL_2_SKELL = 12
WORLD_PARAMS_LVL_3_SKELL = 13

NT_CL_T1 = 14
NT_CL_P1 = 15

NT_IBP_CNTR_1 = 16
NT_IBP_CNTR_2 = 17

NT_H_MED_1 = 18


C_REQ_SCORETYPES = 0
C_LAMBDA_FUNC = 1
C_REQUIRED_TEAM = 2 # Team to be part of required
C_ORDER_NUM = 3 # Lower order means they are checked first and overwritten by higher order nums

R_LENGTH = C_ORDER_NUM+1

data = [
    None, None, None, 0,
    None, None, None, 1,

    "BR,CV", lambda BR,CV: BR/(CV+1)>=2, None, 1,
    "BR,CV", lambda BR,CV: BR/(CV+1)>=3, None, 2,
    "BR,CV", lambda BR,CV: BR/(CV+1)>=4, None, 3,
    "BR,CV", lambda BR,CV: BR/(CV+1)>=5, None, 4,
    "BR,CV", lambda BR,CV: BR/(CV+1)>=6, None, 5,

    "CV,BR", lambda CV,BR: BR/(CV+1)<1.3/1, None, 99999,

    "CV,BR", lambda CV,BR: CV/(BR+1)>=500, None, 1,
    "CV,BR", lambda CV,BR: CV/(BR+1)>=1000, None, 2,
    "CV,BR", lambda CV,BR: CV/(BR+1)>=1500, None, 3,
    
    "CV,BR", lambda CV,BR: BR/(CV+1)>=0.2, None, 4,
    "CV,BR", lambda CV,BR: BR/(CV+1)>=0.5, None, 5,
    "CV,BR", lambda CV,BR: BR/(CV+1)>=0.7, None, 6,

    "CL", lambda CL: CL>=500, None, 1,
    "CL", lambda CL: CL>=800, None, 2,
    
    "CNTR", lambda CNTR: CNTR>=5000, None, 1,
    "CNTR", lambda CNTR: CNTR>=15000, None, 2,

    "MED", lambda MED: MED>=20000, None, 1
    
]