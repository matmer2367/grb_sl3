# Human readable descriptions of the score types (shown in the TIPPS screen).
# EDIT THE TEXTS HERE ONLY - the screen picks them up automatically.
# One row per score type, the code has to match scoretypes.py (C_CODE).
# The name of the score type is read from scoretypes.py, so it is not repeated here.

C_CODE = 0
C_EARNED_BY = 1
C_USED_FOR = 2

R_LENGTH = C_USED_FOR+1

data = [
    "AS",   "Every kill since the last report (10 points per kill). Killing without headshots (e.g. shooting legs) gives ONLY AS. CQC kills count as kills too. Your Liberation is subtracted: AS - LB/2 (nothing if LB is more than 2x the AS).",
            "Job requirements. Keep it LOW for most jobs, high for the spy agency.",

    "TCH",  "Selling items.",
            "Shop prices, job requirements, unlocks (see U in TIPPS).",

    "CV",   "Computed automatically from TCH, CNTR, MED and CL (weighted average). Cannot be earned directly.",
            "Overall rank value for job requirements.",

    "CNTR", "Selling items.",
            "Shop prices, job requirements, unlocks (see U in TIPPS).",

    "BR",   "Brutal killing: headshots since the last report (10 points per headshot), split by PK first: only the part (1 - PK) counts as BR, PK = ((Headshots + CQC kills) / (Headshots + CQC kills + normal kills))^1.5 (1 = only headshots and CQC kills). Then the Liberation bonus works only on this BR part: BR + LB*50/BR. It hits hardest when you mix headshots with normal kills.",
            "Job requirements. Lower is better: keep it LOW for most jobs.",

    "PK",   "Professional Killing: only a temporary value of the score calculation (not saved, not shown). PK = ((Headshots + CQC kills) / (Headshots + CQC kills + normal kills))^1.5 from the round, max 1. Only headshots and CQC kills = 1, none of them = 0, every normal kill lowers it.",
            "Splits the BR gain of the round: (1 - PK) stays BR, PK becomes MLK.",

    "MED",  "Selling items.",
            "Revive price when your operator died (MED:240). Job requirements. Unlocks (see U in TIPPS).",

    "CL",   "Selling items.",
            "Shop prices, job requirements, unlocks (see U in TIPPS).",

    "LB",   "Reporting cleared outposts. Resets to 0 after every kills/headshots report.",
            "Changes how much AS and BR you get from kills and headshots. At 700 a teammate can join.",

    "MLK",  "Mercyless Killer: you only kill with headshots and CQC kills (each CQC kill gives 10 MLK directly, but in the squad phase it gives 70 BR instead). The part PK of the BR gain becomes MLK instead of BR, so the closer you get to headshots only, the more MLK and the less BR.",
            "Makes the WORLD harder, never your jobs. In this order: helicopter patrols, Azrael patrols, enemy drones, Operation Amber Sky. Only MLK/CV counts: the more civil you are, the less MLK matters.",
]
