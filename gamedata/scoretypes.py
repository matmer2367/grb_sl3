ASSAULT = 0
TECHNOLOGY = 1
CIVIL = 2
CONSTRUCTION = 3
BRUTALITY = 4
MEDIC = 5
CLOTH = 6
LIBERATION = 7
MERCYLESS_KILLER = 8

C_NAME = 0
C_CODE = 1
C_PER_ROUND_VALID = 2
C_IS_COMPUTED = 3
C_LAMBDA_COMPUTATION_SCORES_REQUIRED = 4
C_LAMBDA_COMPUTATION = 5

R_LENGTH = C_LAMBDA_COMPUTATION+1

data = [
    "Assault", "AS", False, False, None, None,
    "Technology", "TCH", False, False, None, None,
    "Civil", "CV", False, True, "TCH,CNTR,MED,CL", lambda TCH,CNTR,MED,CL: int((TCH*0.1+CNTR*0.2+MED*4+CL*0.5)/(0.1+0.2+4+0.5)),
    "Construction", "CNTR", False, False, None, None,
    "Brutality", "BR", False, False, None, None,
    "Medic", "MED", False, False, None, None,
    "Cloth", "CL", False, False, None, None,
    "Liberation", "LB", True, False, None, None,
    "Mercyless Killer", "MLK", False, False, None, None
]