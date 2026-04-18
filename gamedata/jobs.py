from . import cosmetics

C_NAME = 0
C_REQUIRED_SCORETYPES_FOR_LAMBDA = 1
C_LAMBDA_CONDITION = 2
C_PATCH_COSMETIC_ID = 3

R_LENGTH = C_PATCH_COSMETIC_ID+1

data = [
    "police", "CV,CL,BR,AS", lambda CV,CL,BR,AS: CV>=1000 and CL>=700 and CV/BR >= 5/1 and CV/AS >= 2/10, cosmetics.PATCHES_AUROA_POLICE,
    ""
]