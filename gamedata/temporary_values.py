# TEMPORARY VALUES
# Values that are only needed shortly while the score of a round is calculated.
# They are NOT part of scoretypes.py: they are never saved, never shown in the menu and
# are cleared again when the calculation is finished.
#
# C_CODE:     short code of the value (used with functions.get_temp_value(code))
# C_NAME:     readable name
# C_LAMBDA:   calculation, gets the (raw) round points AS and BR
#             (AS = kills of the round * 10, BR = headshots of the round * 10)

C_CODE = 0
C_NAME = 1
C_LAMBDA = 2

R_LENGTH = C_LAMBDA+1

PK_EXPONENT = 0.3  # adjust here

def _professional_killing(AS: float, BR: float) -> float:
    '''
    PK = (BR / AS) ^ 0.3  (= BR^0.3 / AS^0.3), capped to 1
    - only headshot kills (BR >= AS)  -> 1
    - every normal kill lowers it, the exponent 0.3 makes the drop slow at first and
      steeper the fewer headshots there are, converging to 0
    - no kills at all (AS = 0) or no headshots (BR = 0) -> 0
    '''
    if AS <= 0 or BR <= 0:
        return 0.0
    return min(1.0, (BR / AS) ** PK_EXPONENT)

data = [
    "PK", "Professional Killing", _professional_killing,
]
