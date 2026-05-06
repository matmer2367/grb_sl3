ASSAULT = 0
TECHNOLOGY = 1
CIVIL = 2
CONSTRUCTION = 3
BRUTALITY = 4
MEDIC = 5
CLOTH = 6
LIBERATION = 7

C_NAME = 0
C_CODE = 1
C_PER_ROUND_VALID = 2
C_IS_COMPUTED = 3
C_LAMBDA_COMPUTATION_SCORES_REQUIRED = 4
C_LAMBDA_COMPUTATION = 5
C_VISIBLE = 6

R_LENGTH = C_VISIBLE+1

data = [
    "Assault", "AS", False, False, None, None, True,
    "Technology", "TCH", False, False, None, None, True,
    "Civil", "CV", False, True, "TCH,CNTR,MED,CL", lambda TCH,CNTR,MED,CL: int((TCH*0.1+CNTR*0.2+MED*4+CL*0.5)/(0.1+0.2+4+0.5)), True,
    "Construction", "CNTR", False, False, None, None, True,
    "Brutality", "BR", False, False, None, None, True,
    "Medic", "MED", False, False, None, None, True,
    "Cloth", "CL", False, False, None, None, True,
    "Liberation", "LB", True, False, None, None, True,

    "OperatorMode", "omo", False, False, None, None, False, # 0 equals no operation currently running. 0+team_id means operation with current team is running

    "trainingUpgrade0", "tu0", False, False, None, None, False,
    "trainingUpgrade1", "tu1", False, False, None, None, False,
    "trainingUpgrade2", "tu2", False, False, None, None, False,
    "trainingUpgrade3", "tu3", False, False, None, None, False,
    "trainingUpgrade4", "tu4", False, False, None, None, False,
    "trainingUpgrade5", "tu5", False, False, None, None, False,
    "trainingUpgrade6", "tu6", False, False, None, None, False,
    "trainingUpgrade7", "tu7", False, False, None, None, False,
    "trainingUpgrade8", "tu8", False, False, None, None, False,
    "trainingUpgrade9", "tu9", False, False, None, None, False,
    "trainingUpgrade10", "tu10", False, False, None, None, False,
    "trainingUpgrade11", "tu11", False, False, None, None, False,
    "trainingUpgrade12", "tu12", False, False, None, None, False,
    "trainingUpgrade13", "tu13", False, False, None, None, False
]