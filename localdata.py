from gamedata import region

# C_ : COLUMN
# R_ : ROW
# R_LENGTH: ROW LENGTH / TOTAL COLUMNS PER ROW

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
changed_unlockings = [] # List of all unlockings that have been changed or upgraded

TEAM_OFFERINGS_NAME = 0
TEAM_OFFERINGS_R_LENGTH = TEAM_OFFERINGS_NAME+1
team_offerings = []
current_team_id = 0

RULES_TEXT_CONTENT = 0
RULES_TEXT_R_LENGTH = RULES_TEXT_CONTENT+1
current_rules_text = []

spawn_region = region.SINKING_COUNTRY

SELLING_CART_ITEM_ID = 0
SELLING_CART_ITEM_AMOUNT = 1
SELLING_CART_R_LENGHT = SELLING_CART_ITEM_AMOUNT+1
selling_cart = []

kills_pivot_is_set = False
headshots_pivot_is_set = False

kills_pivot = 0
headshots_pivot = 0

kills_current = 0
headshots_current = 0

kills_surplus = 0
headshots_surplus = 0