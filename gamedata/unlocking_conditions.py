BASE = 0

C_REQ_SCORETYPES = 0
C_LAMBDA_FUNC = 1
C_ORDER_NUM = 2 # Lower order means they are checked first and overwritten by higher oder nums

R_LENGTH = C_LAMBDA_FUNC+1

data = [
    None, None, 0,
    "AS", lambda AS: AS>=100, 1,
    "CNTR", lambda CNTR: CNTR>=100, 1,
    "BR", lambda BR: BR>=100, 1,
    "MED", lambda MED: MED>=100, 1,
    "CL", lambda CL: CL>=100, 1
]