# REBEL CIVILIAN: second playable character (see functions.switch_character)
# At a very high CV a civilian wakes up from the brainwashing. The event happens only once,
# afterwards the player may switch between the squad operative and the rebel at any time.
REBEL_CV_THRESHOLD = 1000     # CV needed before the event can happen
REBEL_CHANCE_START = 0.05     # chance per report at the threshold
REBEL_CHANCE_MAX = 0.5        # cap of the chance
REBEL_CV_FULL = 3000          # CV at which the cap is reached
REBEL_COOLDOWN_REPORTS = 5   # after the rebel died: reports until the awakening chance is back to normal
REBEL_COOLDOWN_MIN = 0.1      # share of the normal chance right after his death (rises linearly to 1)
REBEL_CV_NEAR = 4000          # CV at which 90 % of the gap to 100 % is closed (95 %); the chance never reaches 100 %

# REBEL STORY ACTS (only while the rebel lives; the progress is lost with his death)
# LB = cumulative liberation points of the rebel (rebel_lb, not reset by sales); an outpost gives 20-700 (avg ~130)
# act 1 "The Hunted": LB (liberation) medium (~5 outposts); Skell Tech takes part of his resources, he does not die
HUNTED_LB_THRESHOLD = 600
HUNTED_LB_FULL = 1200
HUNTED_LB_NEAR = 1800
HUNTED_CHANCE_START = 0.10
HUNTED_CHANCE_MAX = 0.5
HUNTED_LOSS_FRACTION = 0.5      # share of CL/CNTR/TCH Skell Tech destroys
# act 2 "The Network": MLK (10 per headshot or close combat takedown, ~3-7 per outpost, so 500 = ~50 clean kills)
NETWORK_MLK_THRESHOLD = 500
NETWORK_MLK_FULL = 1000
NETWORK_MLK_NEAR = 1500
NETWORK_CHANCE_START = 0.10
NETWORK_CHANCE_MAX = 0.5
# act 3 "The Finale": LB high; the rebel takes the depot and founds a new squad, then he is retired
FINALE_LB_THRESHOLD = 2000
FINALE_LB_FULL = 3500
FINALE_LB_NEAR = 5000
FINALE_CHANCE_START = 0.10
FINALE_CHANCE_MAX = 0.5
# gift for the operative after the meeting (added to his frozen scores)

# the rebel starts in one of the two regions with the settlements of the people (region ids: INFINITY, NEW_STIRLING)
from gamedata import region as _region
REBEL_SPAWN_REGIONS = [_region.INFINITY, _region.NEW_STIRLING]

# DETECTION (rebel only): too many kills / outpost clearances in ONE report make Skell Tech notice him.
# action points = kills of the report + DETECT_OUTPOST_WEIGHT * cleared outposts
# 1st detection = arrest (he survives, loses part of his resources), 2nd detection = execution (his death is final)
DETECT_FREE_ACTIONS = 20        # points per report without any risk
DETECT_STEP = 0.02              # chance per point above that
DETECT_MAX = 0.8                # cap of the chance
DETECT_OUTPOST_WEIGHT = 5       # one cleared outpost counts like this many kills
ARREST_LOSS_FRACTION = 0.5      # share of CL/CNTR/TCH taken away on arrest
MAX_ARRESTS = 1                 # arrests survived, the next detection is the execution
