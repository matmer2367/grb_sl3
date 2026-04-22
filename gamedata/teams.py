from . import cosmetics

NO_TEAM = 0
POLICE = 1
REBELLION_ASSAULT = 2
SCOUT_ENGINEERS = 3
TEAM_ECHELON = 4
ECHELON_COUNTERMEASURE = 5

C_NAME = 0
C_REQUIRED_SCORETYPES_FOR_LAMBDA = 1
C_LAMBDA_CONDITION = 2
C_COSMETIC_ID_UNLOCK = 3

R_LENGTH = C_COSMETIC_ID_UNLOCK+1

data = [
    "no team", None, None, cosmetics.PATCHES_NONE,
    "police", "CV,CL,BR,AS", lambda CV,CL,BR,AS: CV>=1000 and CL>=700 and CV/BR >= 5/1 and CV/AS >= 2/10, cosmetics.PATCHES_AUROA_POLICE,
    "rebellion | assault", "CV,BR,AS", lambda CV,BR,AS: CV >= 250 and CV/BR >= 1/10 and CV/AS>=3/4, cosmetics.PATCHES_ASSAULT,
    "scout | engineers", "TCH,MED,AS", lambda TCH,MED,AS: TCH>=1350 and MED>=700 and MED/AS>=5/3, cosmetics.PATCHES_ENGINEER,
    "team echelon", "CL,MED,BR,CNTR,CV,TCH", lambda CL,MED,BR,CNTR,CV,TCH: CL>=150 and MED>=340 and CNTR>=60 and CV>=500 and TCH>=80 and CL/BR>=5/4, cosmetics.PATCHES_ECHELON_2,
    "echelon | countermeasure", "CL,MED,BR", lambda CL,MED,BR: MED>=1700 and CL/BR>=5/2, cosmetics.PATCHES_ECHELON_4,
    "government agency", "CV,AS", lambda CV,AS: AS/CV>=5/1, cosmetics.HEAD_PROTECTION_MILITARY_BERET
]