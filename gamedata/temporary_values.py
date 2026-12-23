# TEMPORARY VALUES
# Values that are only needed shortly while the score of a round is calculated.
# They are NOT part of scoretypes.py: they are never saved, never shown in the menu and
# are cleared again when the calculation is finished.
#
# C_CODE:     short code of the value (used with functions.get_temp_value(code))
# C_NAME:     readable name
# C_LAMBDA:   calculation, gets the counted kills (headshots + CQC) and the normal kills of the round (raw counts)

C_CODE = 0
C_NAME = 1
C_LAMBDA = 2

R_LENGTH = C_LAMBDA+1

PK_EXPONENT = 1.5  # adjust here

def _professional_killing(counter: float, normal_kills: float) -> float:
    '''
    PK = (counter / (counter + normal_kills)) ^ 1.5, capped to 1
    counter = headshots + CQC kills of the round
    - only counted kills (normal_kills = 0)  -> 1
    - every normal kill lowers it, the higher the exponent the harder normal kills hit
    - no counted kills -> 0
    '''
    total = counter + normal_kills
    if counter <= 0 or total <= 0:
        return 0.0
    return min(1.0, (counter / total) ** PK_EXPONENT)

data = [
    "PK", "Professional Killing", _professional_killing,
]
