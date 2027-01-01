from gamedata import region

# C_ : COLUMN
# R_ : ROW
# R_LENGTH: ROW LENGTH / TOTAL COLUMNS PER ROW

skip_load = False

SCORE_C_TYPE_CODE = 0
SCORE_C_NUM_VALUE = 1
SCORE_R_LENGTH = SCORE_C_NUM_VALUE+1
score = []

SCORE_SURPLUS_C_TYPE_CODE = 0
SCORE_SURPLUS_C_NUM_VALUE = 1
SCORE_SURPLUS_R_LENGTH = SCORE_SURPLUS_C_NUM_VALUE+1
score_surpluses = []

UNLOCKING_SCORETABLE_C_TYPE = 0
UNLOCKING_SCORETABLE_C_CONDITION_ID = 1
UNLOCKING_SCORETABLE_C_SLOT_ID = 2
UNLOCKING_SCORETABLE_C_VALUE_ID = 3
UNLOCKING_SCORETABLE_R_LENGTH = UNLOCKING_SCORETABLE_C_VALUE_ID+1
unlocking_scoretable = []

UNLOCKINGS_C_TYPE = 0
UNLOCKINGS_C_SLOT_ID = 1
UNLOCKINGS_C_VALUE_ID = 2
UNLOCKINGS_C_ORDER_NUM = 3
UNLOCKINGS_R_LENGTH = UNLOCKINGS_C_ORDER_NUM+1
unlockings = []
unlockings_id_list = {} #KEY: ID, VALUE: INDEX AT LIST
unlockings_id_list_get_id = lambda unlock_type, slot_id: f"{unlock_type},{slot_id}"

CHANGED_UNLOCKINGS_C_TYPE = 0
CHANGED_UNLOCKINGS_C_SLOT_ID = 1
CHANGED_UNLOCKINGS_C_VALUE_ID = 2
CHANGED_UNLOCKINGS_C_ORDER_NUM = 3
CHANGED_UNLOCKINGS_R_LENGTH = CHANGED_UNLOCKINGS_C_ORDER_NUM+1
switch_previous = {}  # "type,slot" -> [old value, new value]: what the other character had (shown as comparison after a switch)
loadout = {}  # slot name -> [weapon id, [attachement ids]]: what the player has equipped (entered by the player, per character)
changed_unlockings = [] # List of all unlockings that have been changed or upgraded
acked_unlockings = [] # flat [type, slot, value, ...]: the setup the player has acknowledged (pending changes are derived from it)
# Version of the cosmetic IDs stored in the save. Bump when IDs in cosmetics.py are shifted.
# 1: before HEADSET_REVISION_COMCENTER2 (IDs >= 329 are +1 in version 2)
# Fresh games start at the current version, old saves without the key are migrated on load.
COSMETIC_ID_VERSION = 2
cosmetic_id_version = COSMETIC_ID_VERSION

TEAM_OFFERINGS_NAME = 0
TEAM_OFFERINGS_R_LENGTH = TEAM_OFFERINGS_NAME+1
team_offerings = []
current_team_id = 0

RULES_TEXT_CONTENT = 0
RULES_TEXT_R_LENGTH = RULES_TEXT_CONTENT+1
current_rules_text = []

spawn_region = region.SINKING_COUNTRY
bivouac_region = -1   # per person: region of the bivouac where he was left when the player switched away (-1 = none)
current_region = -1   # where the player stands right now (asked before a character switch / respawn), shared by both persons

SELLING_CART_ITEM_ID = 0
SELLING_CART_ITEM_AMOUNT = 1
SELLING_CART_BUYER = 2   # buyer index fixed when the item was put into the cart (-1 = best price)
SELLING_CART_R_LENGHT = SELLING_CART_BUYER+1
market_cart = []

WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX = 0
WEAPONS_CONFISCATION_CART_C_AMOUNT = 1
WEAPONS_CONFISCATION_CART_R_LENGTH = WEAPONS_CONFISCATION_CART_C_AMOUNT+1
weapons_confiscation_cart = []

WEAPONS_STORAGE_C_WEAPON_ID = 0
WEAPONS_STORAGE_C_WEAPON_STATE = 1
WEAPONS_STORAGE_C_ASSAULT_LVL = 2
WEAPONS_STORAGE_C_ACCURACY_LVL = 3
WEAPONS_STORAGE_C_STEALTH_LVL = 4
WEAPONS_STORAGE_R_LENGTH = WEAPONS_STORAGE_C_STEALTH_LVL+1
weapons_storage = []

JOB_OFFERINGS_C_ID = 0
JOB_OFFERINGS_C_NAME = 1
JOB_OFFERINGS_C_REQ_SCORETYPES = 2
JOB_OFFERINGS_C_COSMETIC_ID_UNLOCK = 3
JOB_OFFERINGS_R_LENGTH = JOB_OFFERINGS_C_COSMETIC_ID_UNLOCK+1
job_offerings = []
job_offerings_notification = False

CTEAMMATES_C_ID = 0
CTEAMMATES_R_LENGTH = CTEAMMATES_C_ID+1
current_teammates = []

REGISTERED_OUTPOSTS_C_REGION_ID = 0
REGISTERED_OUTPOSTS_C_NAME = 1
REGISTERED_OUTPOSTS_C_CONTEXT = 2
REGISTERED_OUTPOSTS_R_LENGTH = REGISTERED_OUTPOSTS_C_CONTEXT+1
registered_outposts = []

kills_pivot_is_set = False
headshots_pivot_is_set = False

kills_pivot = 0
headshots_pivot = 0

kills_current = 0
headshots_current = 0

# CQC kills (close combat) as last reported total, see REGISTER_CQC_CURRENT
cqc_current = 0
squad_reports = 0             # reports survived while in a squad of the squad phase (squad progression stages; reset when the squad dies / is joined)
reports_survived = 0          # reports this person got through without dying (white hair after HAIR_WHITE_REPORTS, once in the squad phase)
cqc_pivot = 0
cqc_pivot_is_set = False
# True while the pivots are entered after a death / lost save: the weapon instruction page follows them
weapons_instruction_pending = False
# CQC kills of the current report (not saved; set by REGISTER_CQC_CURRENT, used by REGISTER_HEADSHOTS_CURRENT)
cqc_surplus = 0

# number of reported rounds (every finished headshots report); used by the item statistics
round_number = 0
market_saturation = {}   # "buyer,category" -> base value sold lately (global, both characters trade on the same market)
buyer_growth = {}   # "buyer" -> accumulated paid (demand weighted) value delivered
buyer_growth_hist = {}   # "buyer" -> growth after each report
firms_founded = {}   # job firm (str buyer) -> report number of founding
firms_dissolved = False   # raid phase: firms >= 2 are deleted
shares = {}   # "buyer" -> owned percent of the firm
firms_taken = {}   # "buyer" -> report number of the Skell buyout (the firm is evil from then on)
firm_supplied = {}   # "buyer" -> last report in which the player delivered to the firm (cheap supply)
firm_crisis = {}   # "buyer" -> report until which the firm is in crisis
firm_embargo = {}   # "buyer" -> report until which Sentinel blocks the transport of the firm
firm_exclusive = {}   # "buyer" -> "forced"|"voluntary": exclusive contract with Skell (forced = threatened, voluntary = protection from crises) (no substitute supplier any more)
help_unlocked = []   # stocks help topics seen so far ("raid", "offshore", "bankrupt", "giants")
firms_replace = []   # report numbers at which a new good firm replaces a bankrupt one
firms_declined = {}   # "buyer" -> report number: the player refused a Skell offer, Skell will raid the firm
newgen_firms = []   # generated firms [name, text, categories, size, offshore (optional, True = offshore firm)] (id = buyers.NEWGEN_FIRST + index)
newgen_target = 0   # planned number of newgen firms (2-3), 0 = not planned yet
newgen_start = -1   # report number from which newgen firms may appear (-1 = no raid yet)
firms_raided = {}   # "buyer" -> report number of the Skell raid (the firm is gone)
own_firms = []   # player own firms: dicts (name, kind, offshore, capital, size, pool, carry, founded, share, last, out)
firm_penalty = {}   # "buyer" -> reports the demand of the firm stays dampened

kills_surplus = 0
headshots_surplus = 0

# SQUAD PHASE (after the Skell Tech raid, see gamedata/squads.py)
squad_hint_seen = False       # the early hint story about the squads was shown (once per life)
teammate_setups = {}            # teammate id -> [weapon id, top color id] (fixed when he joins, shown again in the menu)
cover_reports = 0              # reports without a raid chance left (bought with LAY LOW / COVER TRACKS)
captures = 0                   # times captured by Skell Tech while no squad knew the player (3rd = real death)
exiled = False                 # one-time pre-raid exile of a NoTeam player (permanent flag, also after leaving the exile)
raid_round = -1000            # report number of the Skell raid on the old teams (cooldown of the "wiped out" label)
teams_destroyed = False        # True after a Skell Tech raid without squad: all old teams/jobs are gone until death
inherited_conditions = []      # team-bound reward conditions of the last team, kept active in the squad phase
held_world_conds = []          # world parameter conditions that are active now (hysteresis: kept until clearly below the threshold)
squad_phase = False        # True once the player joined the underground squads
squads_alive = []            # ids of the squads that still exist (squads of dead players are deleted)
current_squad_id = -1        # -1 = no squad chosen yet
generated_squads = []        # squads founded at the rebel finale (shared by both persons, see squads.build_row)

# REBEL CIVILIAN (second character, see gamedata/rebel.py)
switch_pending = False       # a character switch waits for the last STOCK MARKET report
rebel_cooldown = 0           # reports left until the awakening chance is back to normal (after the rebel died)
not_owned_weapons = []        # checklist: weapon ids the player has NOT unlocked in the game yet (empty = owns everything)
not_owned_cosmetics = []      # checklist: cosmetics the player does NOT own, encoded slot*10000+value
locked_conditions = []         # checklist: story/feature conditions (ids) the player has NOT reached in the game (empty = all reached)
ownership_initialized = False   # not saved: True once the checklist was filled/kept for a fresh start
dev_mode = False             # easter egg: shows the developer keys (toggled by a secret command in the main menu)
rebel_unlocked = False      # the awakening event happened (switching is possible from now on)
rebel_inherited_look = []    # [slot, value] pairs: the look of the retired rebel, taken over once by the next new squad person
rebel_retired = False        # the rebel finished his story: he is not played any more
rebel_active = False         # True while the rebel is played
rebel_heat = 0               # detection risk points of the rebel, grows with every report, reset by a timeskip in the bivouac
report_clearances = 0        # outposts the rebel cleared since the last report (detection risk)
rebel_lb = 0                # LB the rebel earned for his story (cumulative per act, not reset by sales)
rebel_act = 0                # story progress of the current rebel (0 none, 1 hunted, 2 network, 3 finale); reset with his death
rebel_stash = {}             # saved state of the character that is currently NOT played (functions.PERSONA_KEYS)
