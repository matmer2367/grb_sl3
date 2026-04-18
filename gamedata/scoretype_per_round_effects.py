from . import scoretypes

C_CODE_EFFECT_FROM = 0
C_CODE_EFFECT_ON = 1
C_LAMBDA_CALC = 2

R_LENGTH = C_LAMBDA_CALC+1

data = [
    "LB", "AS", lambda LB,AS: AS*(1+LB),
    "LB", "CV", lambda LB,CV: CV*(1+LB*0.2),
    "LB", "BR", lambda LB,BR: BR*(1+LB*2),
    "LB", "MED", lambda LB,MED: MED*(1+LB*3)
]