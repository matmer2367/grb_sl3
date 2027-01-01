# SQUADS (squad phase, after the Skell Tech raid)
# Replaces the old jobs (gamedata/teams.py) once the squad phase has started.
#
# C_NAME:                       name of the squad
# C_REQUIRED_SCORETYPES:        score codes passed to the lambda (comma separated)
# C_LAMBDA_CONDITION:           requirement to join the squad
# C_REQ_TEXT:                   requirement shown to the player
# C_LORE:                       short description
# C_TEAMMATE_ID:                permanent teammate (permafriend) of the squad, index in teammates.py

from . import teammates

# Raid trigger / squad phase thresholds (adjust here)
RAID_SCORE_THRESHOLD = 300      # CV, MLK or AS at least this high -> the raid can happen
RAID_CHANCE = 0.25              # chance per check (after a sell report / game start) for a loud player
RAID_CHANCE_QUIET = 0.0         # chance per check for a quiet player (BR = 0): no raid without brutality; rises linearly up to RAID_CHANCE at BR_LOUD
BR_LOUD = 500
# Delaying the raid (keeps the teams hidden longer; only possible before the raid)
LAY_LOW_PRICE = "CL:100"        # [LAY LOW] on the jobs page: no raid for the next reports
LAY_LOW_REPORTS = 3
COVER_TRACKS_PRICE = "CL:30"    # [COVER TRACKS] on the sell summary: no raid for this report
COVER_TRACKS_REPORTS = 1
MAX_COVER_REPORTS = 6
# Early hint story (after the raid, no squad yet): the player hears that the squads exist. Does not let him join.
HINT_MLK_THRESHOLD = 300        # MLK at least this high -> the hint can happen
HINT_CHANCE = 0.25              # chance per check (after a sell report / game start), once per life
PEACEFUL_BR_MAX = 100           # BR below this and no raid yet: the squads contact the player without a raid (needs HIGH_SCORE_THRESHOLD + a met squad requirement)
HIGH_SCORE_THRESHOLD = 1000    # MLK or AS at least this high (and a squad requirement met) -> the squads contact the player

SHADOW_CELL = 0
GHOST_COURIERS = 1
SILENT_ARCHIVE = 2
NIGHT_HARVEST = 3
SALT_WARDENS = 4      # exile squads (visible to exiled players; normal players may join too)
DRIFTWOOD_CELL = 5
NORMAL_ONLY_IDS = (SHADOW_CELL, GHOST_COURIERS, SILENT_ARCHIVE, NIGHT_HARVEST)   # secret to exiled players

C_NAME = 0
C_REQUIRED_SCORETYPES = 1
C_LAMBDA_CONDITION = 2
C_REQ_TEXT = 3
C_LORE = 4
C_TEAMMATE_ID = 5

R_LENGTH = C_TEAMMATE_ID+1

data = [
    "shadow cell", "MLK,AS", lambda MLK,AS: MLK>=700 or AS>=1000, "MLK:700 OR AS:1000",
    "Silent hunters. They remove targets of Skell Tech without leaving a trace.", teammates.FURY,
    "ghost couriers", "CV,CL", lambda CV,CL: CV>=400 and CL>=150, "CV:400,CL:150",
    "Smuggle people and goods past every checkpoint of the island.", teammates.FIXIT,
    "silent archive", "TCH,MED", lambda TCH,MED: TCH>=600 and MED>=300, "TCH:600,MED:300",
    "Keep the proof of Skell Tech's crimes hidden and safe, spread over many places.", teammates.VASILY,
    "night harvest", "AS,MLK", lambda AS,MLK: AS>=600 or MLK>=1000, "AS:600 OR MLK:1000",
    "Strike fast at night and vanish before the first alarm is raised.", teammates.FURY,
    "salt wardens", "CL,MED", lambda CL,MED: CL>=200 and MED>=200, "CL:200,MED:200",
    "Castaways of the outer islands. They survived the exile and guard the shores of those who follow.", teammates.VASILY,
    "driftwood cell", "TCH,CNTR", lambda TCH,CNTR: TCH>=300 and CNTR>=300, "TCH:300,CNTR:300",
    "Build and repair everything from wreckage. Nothing is ever thrown away on the islands.", teammates.FIXIT,
]

BASE_ROWS = len(data) // R_LENGTH           # rows of the fixed squads; generated squads are appended behind them

# Generated squads (founded at the finale of the rebel). Parameters are saved as plain data (localdata.generated_squads).
GEN_ADJECTIVES = ["iron", "pale", "quiet", "broken", "hollow", "silver", "last", "red", "salt", "cold", "wild", "grey"]
GEN_NOUNS = ["lantern", "crows", "harbor", "orchard", "wolves", "compass", "bridge", "embers", "thorn", "tide", "foxes", "anvil"]
GEN_CODES = ["AS", "TCH", "CV", "CNTR", "MED", "CL", "MLK"]
GEN_THRESHOLDS = (300, 900, 50)   # min, max, step of the required score
GEN_LORE = [
    "Founded by a cell of former civilians. They know every cellar and back road of the island.",
    "Born from a night of bread and bandages. Small, stubborn and hard to find.",
    "Villagers, mechanics and a few deserters. Skell Tech never learned their name.",
    "They started with a cut fence and a chalk mark. Now they strike where nobody expects them.",
]

def build_row(spec: dict) -> list:
    thr = list(spec["thr"])
    codes = list(spec["codes"])
    return [spec["name"], ",".join(codes), (lambda *v, thr=thr: all(x >= t for x, t in zip(v, thr))),
            ",".join(f"{c}:{t}" for c, t in zip(codes, thr)), spec["lore"], spec["teammate"]]

def register_generated(specs: list) -> None:
    '''Makes data contain exactly the fixed squads plus the given generated ones (ids = row index).'''
    del data[BASE_ROWS*R_LENGTH:]
    for spec in specs:
        data.extend(build_row(spec))
