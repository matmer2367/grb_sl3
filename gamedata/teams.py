from . import cosmetics

NO_TEAM = 0
POLICE_SCOUT = 1
REBELLION_ASSAULT = 2
SCOUT_ENGINEERS = 3
TEAM_ECHELON = 4
ECHELON_COUNTERMEASURE = 5
GOVERNMENT_AGENCY = 6

C_NAME = 0
C_REQUIRED_SCORETYPES_FOR_LAMBDA = 1
C_LAMBDA_CONDITION = 2
C_COSMETIC_PATCH_ID_UNLOCK = 3

R_LENGTH = C_COSMETIC_PATCH_ID_UNLOCK+1

data = [
    "no team", None, None, cosmetics.PATCHES_NONE,
    "police | scout", "CV,CL,BR,AS", lambda CV,CL,BR,AS: CV>=1000 and CL>=700 and (CV/BR >= 5/1 if BR>0 else True) and (CV/AS >= 2/10 if AS>0 else True), cosmetics.PATCHES_AUROA_POLICE,
    "rebellion | assault", "CV,BR,AS", lambda CV,BR,AS: CV >= 250 and (CV/BR >= 1/10 if BR>0 else True) and (CV/AS>=3/4 if AS>0 else True), cosmetics.PATCHES_ASSAULT,
    "rebellion | engineers", "TCH,MED,AS", lambda TCH,MED,AS: TCH>=1350 and MED>=700 and (MED/AS>=5/3 if AS>0 else True), cosmetics.PATCHES_ENGINEER,
    "echelon agent", "CL,MED,BR,CNTR,CV,TCH", lambda CL,MED,BR,CNTR,CV,TCH: CL>=150 and MED>=340 and CNTR>=60 and CV>=500 and TCH>=80 and (CL/BR>=5/4 if BR>0 else True), cosmetics.PATCHES_ECHELON_2,
    "echelon | countermeasure", "CL,MED,BR", lambda CL,MED,BR: MED>=1700 and (CL/BR>=5/2 if BR>0 else True), cosmetics.PATCHES_ECHELON_4,
    "government | spy agency", "CV,AS", lambda CV,AS: AS>=1000 and (AS/CV>=5/1 if CV>0 else True), None
]