# Human readable descriptions of the score types (shown in the TIPPS screen).
# EDIT THE TEXTS HERE ONLY - the screen picks them up automatically.
# One row per score type, the code has to match scoretypes.py (C_CODE).
# The name of the score type is read from scoretypes.py, so it is not repeated here.

C_CODE = 0
C_EARNED_BY = 1
C_USED_FOR = 2

R_LENGTH = C_USED_FOR+1

data = [
    "AS",   "Kills since the last report (10 points per kill). Your Liberation is subtracted: AS - LB/2 (nothing if LB is more than 2x the AS).",
            "Job requirements. Keep it LOW for most jobs, high for the spy agency.",

    "TCH",  "Selling items.",
            "Shop prices and job requirements.",

    "CV",   "Computed automatically from TCH, CNTR, MED and CL (weighted average). Cannot be earned directly.",
            "Overall rank value for job requirements.",

    "CNTR", "Selling items.",
            "Shop prices and job requirements.",

    "BR",   "Headshot kills since the last report (10 points per headshot), plus a Liberation bonus: BR + LB*50/BR. The gain of a round is weighted by (1 - PK), so normal kills instead of headshots make the gain count more.",
            "Job requirements. Keep it LOW for most jobs.",

    "MED",  "Selling items.",
            "Revive price when your operator died (MED:240). Job requirements.",

    "CL",   "Selling items.",
            "Shop prices and job requirements.",

    "LB",   "Reporting cleared outposts. Resets to 0 after every kills/headshots report.",
            "Changes how much AS and BR you get from kills and headshots. At 700 a teammate can join.",

    "MLK",  "The part of the BR gain of a round that is not counted as BR: weighted by PK, so almost only headshots give MLK instead of BR.",
            "Not used yet.",
]
