import localdata
import random
from gamedata import cosmetic_slots, cosmetics, scoretypes, scoretype_per_round_effects, teammates, teammates_allowed_weapontypes, teammates_clothing_colors, teams, unlocking_conditions, unlocking_types, unlocking_types_conversion_at_load, cosmetic_random_sets, unlockings_scoretable_base, items, weapon_types, weapons, temporary_values
import yaml

def data_iterate_index(data: list, r_len: int):
    '''
    Returns Index (i*r_rlen)
    '''
    size = data.__len__() // r_len
    for i in range(size):
        yield i*r_len

def data_iterate_set(data: list, r_len: int):
    size = data.__len__() // r_len
    for i in range(size):
        res = []
        for j in range(r_len):
            res.append(data[i*r_len+j])
        yield res
        res.clear()

def data_select_columns(data: list, r_len: int, *column_c: list) -> list:
    res = []
    for i in data_iterate_index(data, r_len):
        for c in column_c:
            res.append(data[i+c])
    return res

def data_find(data: list, r_len: int, column_c: int, search_value: any) -> int:
    '''
    Returns the first found index from data (-> i*r_len).
    Returns -1 if nothing found
    '''
    for i in range(data.__len__()//r_len):
        if data[i*r_len+column_c] == search_value:
            return i*r_len
    return -1

def data_filter(data: list, r_len: int, column_c: int, filter_value: any) -> list:
    '''
    Returns the filtered datalist
    '''
    res = []
    for i in range(data.__len__()//r_len):
        if data[i*r_len+column_c] == filter_value:
            for j in range(r_len):
                res.append(data[i*r_len+j])
    return res

def data_group_by_max(data: list, r_len: int, group_by_column: int, aggr_column: int) -> list:
    '''
    Returns the table but grouped by the max() aggregation.
    Returns table with only r_len of 2 (C_GROUP_BY_COLUMN=0; C_AGGR_COLUMN=1)
    '''
    res = []
    for i in range(data.__len__()//r_len):
        aggr_column_value = data[i*r_len+aggr_column]
        group_by_column_value = data[i*r_len+group_by_column]
        res_aggr_col_idx = data_find(res, 2, 0, group_by_column_value)
        if res_aggr_col_idx == -1:
            res.append(group_by_column_value)
            res.append(aggr_column_value)
        else:
            res[res_aggr_col_idx+1] = aggr_column_value if aggr_column_value > res[res_aggr_col_idx+1] else res[res_aggr_col_idx+1]
    return res

def load_score() -> None:
    d = scoretypes.data
    rlen = scoretypes.R_LENGTH
    size = d.__len__() // rlen

    dscore = localdata.score
    dss = localdata.score_surpluses

    for i in range(size):
        dscore.append(d[i*rlen+scoretypes.C_CODE])  #C_CODE
        dscore.append(0)                            #NUM_VALUE
        dss.append(d[i*rlen+scoretypes.C_CODE])
        dss.append(0)

def sync_scores_with_scoretypes() -> None:
    '''
    Brings localdata.score / score_surpluses in line with scoretypes.py (same order, same length).
    Needed so that saves written before a new score type existed get the new type with value 0.
    '''
    def rebuild(old: list, rlen: int) -> list:
        old_values = {old[i*rlen]: old[i*rlen+1] for i in range(old.__len__() // rlen)}
        res = []
        for code in data_select_columns(scoretypes.data, scoretypes.R_LENGTH, scoretypes.C_CODE):
            res.append(code)
            res.append(old_values.get(code, 0))
        return res
    localdata.score = rebuild(localdata.score, localdata.SCORE_R_LENGTH)
    localdata.score_surpluses = rebuild(localdata.score_surpluses, localdata.SCORE_SURPLUS_R_LENGTH)

def get_score_value(type: str) -> int:
    d = localdata.score
    rlen = localdata.SCORE_R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        if d[i*rlen+localdata.SCORE_C_TYPE_CODE] == type:
            return d[i*rlen+localdata.SCORE_C_NUM_VALUE]
    return None

def set_score(type: str, num: int) -> None:
    d = localdata.score
    rlen = localdata.SCORE_R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        if d[i*rlen+localdata.SCORE_C_TYPE_CODE] == type:
            d[i*rlen+localdata.SCORE_C_NUM_VALUE] = num
            return

def get_score_overview_store_string() -> str:
    return f"CURRENT SCORE: [CNTR:{get_score_value('CNTR')},CL:{get_score_value('CL')},TCH:{get_score_value('TCH')}]"

def get_score_overview_death_screen_string() -> str:
    return f"CURRENT SCORE: [MED:{get_score_value('MED')}]"

def add_score_surplus(type: str, num: int) -> None:
    d = localdata.score_surpluses
    rlen = localdata.SCORE_SURPLUS_R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        if d[i*rlen+localdata.SCORE_SURPLUS_C_TYPE_CODE] == type:
            if scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_IS_COMPUTED]:
                return
            d[i*rlen+localdata.SCORE_SURPLUS_C_NUM_VALUE] += int(num)
            return

def add_surpluses_to_scores():
    ds = localdata.score
    dsrlen = localdata.SCORE_R_LENGTH
    dssize = ds.__len__() // dsrlen

    dss = localdata.score_surpluses

    for i in range(dssize):
        ds[i*dsrlen+localdata.SCORE_C_NUM_VALUE] += dss[i*dsrlen+localdata.SCORE_SURPLUS_C_NUM_VALUE]

def reset_score_surpluses():
    dss = localdata.score_surpluses
    dssrlen = localdata.SCORE_SURPLUS_R_LENGTH
    dsssize = dss.__len__() // dssrlen

    for i in range(dsssize):
        dss[i*dssrlen+localdata.SCORE_SURPLUS_C_NUM_VALUE] = 0

def reset_score_preound_valid():
    ds = localdata.score
    dsrlen = localdata.SCORE_R_LENGTH
    dssize = ds.__len__() // dsrlen

    dst = scoretypes.data
    dstrlen = scoretypes.R_LENGTH
    dstsize = dst.__len__() // dstrlen

    for i in range(dssize):
        type_code = ds[i*dsrlen+localdata.SCORE_C_TYPE_CODE]

        for j in range(dstsize):
            if dst[j*dstrlen+scoretypes.C_PER_ROUND_VALID] and dst[j*dstrlen+scoretypes.C_CODE] == type_code:
                ds[i*dsrlen+localdata.SCORE_C_NUM_VALUE] = 0
                break

def get_score_values_types_rawstr(types: str) -> list:
    res = []
    types = types.split(",")
    for type in types:
        score_type_val = get_score_value(type)
        if score_type_val is not None:
            res.append(score_type_val)
    return res

def check_score_values_price_buyable_rawstr(types: str) -> bool:
    sentences = types.split(",")
    for sentence in sentences:
        sentence = sentence.split(":")
        type = sentence[0]
        value = int(sentence[1])
        current = get_score_value(type)
        if current is None or current < value:
            return False
    return True

def subtract_from_scores_rawstr(types: str):
    sentences = types.split(",")
    for sentence in sentences:
        sentence = sentence.split(":")
        type = sentence[0]
        value = int(sentence[1])
        set_score(type, get_score_value(type)-value)

def compute_scores():
    dscore = scoretypes.data
    dscorerlen = scoretypes.R_LENGTH
    dscoresize = dscore.__len__() // dscorerlen

    dspre = scoretype_per_round_effects.data
    dsprerlen = scoretype_per_round_effects.R_LENGTH
    dspresize = dspre.__len__() // dsprerlen

    dls = localdata.score
    dlsrlen = localdata.SCORE_R_LENGTH
    dlssize = dls.__len__() // dlsrlen

    for i in range(dlssize):
        score_code = dls[i*dlsrlen+localdata.SCORE_C_TYPE_CODE]

        # find score and check for computation bool. Compute if computation is activated
        for j in range(dscoresize):
            if dscore[j*dscorerlen+scoretypes.C_CODE] == score_code and dscore[j*dscorerlen+scoretypes.C_IS_COMPUTED]:
                comp_score_required_str = dscore[j*dscorerlen+scoretypes.C_LAMBDA_COMPUTATION_SCORES_REQUIRED]
                values = get_score_values_types_rawstr(comp_score_required_str)
                set_score(score_code, dscore[j*dscorerlen+scoretypes.C_LAMBDA_COMPUTATION](*values))
                break

# TEMPORARY VALUES (see gamedata/temporary_values.py) - never saved
temp_values = {}

def compute_temp_values(as_points: float, br_points: float) -> None:
    '''Calculates all temporary values from the raw round points of AS and BR.'''
    temp_values.clear()
    d = temporary_values.data
    rlen = temporary_values.R_LENGTH
    for i in range(d.__len__() // rlen):
        temp_values[d[i*rlen+temporary_values.C_CODE]] = d[i*rlen+temporary_values.C_LAMBDA](as_points, br_points)

def get_temp_value(code: str, default: float = None) -> float:
    return temp_values.get(code, default)

def clear_temp_values() -> None:
    temp_values.clear()

def unlocking_type_is_randomize_req(type_id: int) -> bool:
    d = unlocking_types.data
    rlen = unlocking_types.R_LENGTH
    size = d.__len__() // rlen
    return d[type_id*rlen+unlocking_types.C_RANDOMIZATION_REQ]

def get_randomized_cosmetic_slot(unlock_type: int, id: int) -> int:
    if unlocking_type_is_randomize_req(unlock_type):
        random_id_list = []
        d = cosmetic_random_sets.data
        rlen = cosmetic_random_sets.R_LENGTH
        size = d.__len__() // rlen
        
        for i in range(size):
            if id == d[i*rlen+cosmetic_random_sets.C_SET_ID]:
                random_id_list.append(d[i*rlen+cosmetic_random_sets.C_COSMETIC_VALUE])

        if random_id_list.__len__() == 0:
            return -1
        else:
            return random.choice(random_id_list)
    return -1

def load_unlocking_table():
    ud = unlockings_scoretable_base.data
    urlen = unlockings_scoretable_base.R_LENGTH
    usize = ud.__len__() // urlen

    dest_d = localdata.unlocking_scoretable

    utcd = unlocking_types_conversion_at_load.data
    utcdrlen = unlocking_types_conversion_at_load.R_LENGTH
    utcdsize = utcd.__len__() // utcdrlen

    for i in range(usize):
        u_type = ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE]
        randomize_req = unlocking_type_is_randomize_req(u_type)

        if randomize_req:
            unlock_type_from = ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE]
            conversion_type_found_and_replaced = False
            for j in range(utcdsize):
                if unlock_type_from == utcd[j*utcdrlen+unlocking_types_conversion_at_load.C_CONVERSION_TYPE_FROM]:
                    dest_d.append(utcd[j*utcdrlen+unlocking_types_conversion_at_load.C_CONVERSION_TYPE_TO])
                    conversion_type_found_and_replaced = True
                    break
            if not conversion_type_found_and_replaced:
                dest_d.append(ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE])
        else:
            dest_d.append(ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE])
        dest_d.append(ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_CONDITION_ID])
        dest_d.append(ud[i*urlen+unlockings_scoretable_base.C_SLOT_ID])
        if randomize_req:
            dest_d.append(get_randomized_cosmetic_slot(u_type, ud[i*urlen+unlockings_scoretable_base.C_VALUE_ID]))
        else:
            dest_d.append(ud[i*urlen+unlockings_scoretable_base.C_VALUE_ID])

def unlock_condition_is_met(cond_id: int, unlock_index: int | None) -> bool:
    ucd = unlocking_conditions.data
    ucrlen = unlocking_conditions.R_LENGTH

    req_scoretypes_str = ucd[cond_id*ucrlen+unlocking_conditions.C_REQ_SCORETYPES]
    lambda_func = ucd[cond_id*ucrlen+unlocking_conditions.C_LAMBDA_FUNC]
    req_team = ucd[cond_id*ucrlen+unlocking_conditions.C_REQUIRED_TEAM]
    order_num = ucd[cond_id*ucrlen+unlocking_conditions.C_ORDER_NUM]

    team_fullfilled = req_team == localdata.current_team_id if req_team is not None else True
    lambda_fullfilled = lambda_func(*get_score_values_types_rawstr(req_scoretypes_str)) if req_scoretypes_str is not None else True
    if unlock_index == None:
        return team_fullfilled and lambda_fullfilled
    else:
        return team_fullfilled and lambda_fullfilled and localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_ORDER_NUM] < order_num

def get_new_teammate_random_weapon_id() -> int:
    '''
    Returns -1 if there are no allowed weapons
    '''
    wp_usage_permissions = get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)
    allowed_weapons = []
    for v in data_iterate_set(wp_usage_permissions, localdata.UNLOCKINGS_R_LENGTH):
        if v[localdata.UNLOCKINGS_C_VALUE_ID] == True:
            allowed_weapons.extend(v)
    allowed_weapons = data_select_columns(allowed_weapons, localdata.UNLOCKINGS_R_LENGTH, localdata.UNLOCKINGS_C_SLOT_ID)
    allowed_weapon_types_teammates = data_select_columns(teammates_allowed_weapontypes.data, teammates_allowed_weapontypes.R_LENGTH, teammates_allowed_weapontypes.C_TYPE_ID)
    res = []
    for wp_id in allowed_weapons:
        if weapons.data[wp_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE] in allowed_weapon_types_teammates:
            res.append(wp_id)
    if res.__len__() == 0:
        return -1
    else:
        return random.choice(res)

def get_new_teammate_random__top_color_id():
    return random.choice(teammates_clothing_colors.data)

def pick_teammate_id() -> int:
    '''
    Returns the id (index in teammates.data) of a random teammate that is not yet in the team.
    Returns -1 if every teammate is already assigned.
    '''
    total = teammates.data.__len__() // teammates.R_LENGTH
    free_ids = [i for i in range(total) if i not in localdata.current_teammates]
    if free_ids.__len__() == 0:
        return -1
    return random.choice(free_ids)

# clear unblocks array before executing, for enabling downgrading
def unblock_unlockings():
    usbd = localdata.unlocking_scoretable
    udbrlen = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    udbsize = usbd.__len__() // udbrlen

    unlockings_before = []
    for val in localdata.unlockings:
        unlockings_before.append(val) #makes copy of old array
    localdata.unlockings.clear()
    localdata.unlockings_id_list.clear()
    localdata.changed_unlockings.clear()

    for i in range(udbsize):
        unlock_type = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_TYPE]
        cond_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_CONDITION_ID]
        slot_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_SLOT_ID]
        value_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_VALUE_ID]

        il_id = localdata.unlockings_id_list_get_id(unlock_type, slot_id)
        unlock_index = localdata.unlockings_id_list.get(il_id)

        if not unlock_condition_is_met(cond_id, unlock_index):
            continue

        if unlock_index == None:
            localdata.unlockings_id_list[il_id] = localdata.unlockings.__len__()
            localdata.unlockings.append(unlock_type)
            localdata.unlockings.append(slot_id)
            localdata.unlockings.append(value_id)
            localdata.unlockings.append(unlocking_conditions.data[cond_id*unlocking_conditions.R_LENGTH+unlocking_conditions.C_ORDER_NUM])
        else:
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_TYPE] = unlock_type
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_SLOT_ID] = slot_id
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_VALUE_ID] = value_id
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_ORDER_NUM] = unlocking_conditions.data[cond_id*unlocking_conditions.R_LENGTH+unlocking_conditions.C_ORDER_NUM]

    # CHECK FOR TEAM COSMETIC
    team_cosmetic_patch_id = teams.data[localdata.current_team_id*teams.R_LENGTH+teams.C_COSMETIC_PATCH_ID_UNLOCK]
    if team_cosmetic_patch_id is not None:
        unlock_type = unlocking_types.COSMETIC
        slot_id = cosmetic_slots.PATCHES
        value_id = team_cosmetic_patch_id
        il_id = localdata.unlockings_id_list_get_id(unlock_type, slot_id)
        unlock_index = localdata.unlockings_id_list.get(il_id)
        if unlock_index == None:
            localdata.unlockings_id_list[il_id] = localdata.unlockings.__len__()
            localdata.unlockings.append(unlock_type)
            localdata.unlockings.append(slot_id)
            localdata.unlockings.append(value_id)
            localdata.unlockings.append(9999)
        else:
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_TYPE] = unlock_type
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_SLOT_ID] = slot_id
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_VALUE_ID] = value_id
            localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_ORDER_NUM] = 9999

    for i in range(unlockings_before.__len__()//localdata.UNLOCKINGS_R_LENGTH):
        order_num_before = unlockings_before[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_ORDER_NUM]
        order_num_after = localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_ORDER_NUM]

        if order_num_before != order_num_after or (unlockings_before[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID] == localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID] and unlockings_before[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID] != localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID]):
            localdata.changed_unlockings.append(localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_TYPE])
            localdata.changed_unlockings.append(localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_SLOT_ID])
            localdata.changed_unlockings.append(localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_VALUE_ID])
            localdata.changed_unlockings.append(localdata.unlockings[i*localdata.UNLOCKINGS_R_LENGTH+localdata.UNLOCKINGS_C_ORDER_NUM])

def convert_sell_scorepoints_str_list(input: str, multiplier: int) -> list:
    res = []
    split_input = input.split(",")
    for splits in split_input:
        last_split = splits.split(":")
        score_code = last_split[0]
        value = int(last_split[1])*multiplier
        res.append((score_code, value))
    return res

def add_sell_values_to_score_surpluses():
    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    dsize = d.__len__() // drlen

    for i in range(dsize):
        read_item_id = d[i*drlen+localdata.SELLING_CART_ITEM_ID]
        read_item_amount = d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT]
        # TODO: check if item is buyable, if so then remove score surpluses
        score_points_str = items.data[read_item_id*items.R_LENGTH+items.C_SELL_SCOREPOINTS]

        for j in convert_sell_scorepoints_str_list(score_points_str, read_item_amount):
            score_code = j[0]
            value = j[1]
            add_score_surplus(score_code, value)

def get_unlockings_filter(type_id: int) -> list:
    du = localdata.unlockings
    durlen = localdata.UNLOCKINGS_R_LENGTH
    dusize = du.__len__() // durlen
    res = []

    for i in range(dusize):
        if du[i*durlen+localdata.UNLOCKINGS_C_TYPE] == type_id:
            for j in range(localdata.UNLOCKINGS_R_LENGTH):
                res.append(du[i*durlen+j])
    return res

def update_rules_text():
    rules_text_unlocked = get_unlockings_filter(unlocking_types.RULE_IN_TEXT)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    localdata.current_rules_text.clear()
    for val in rules_text_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            localdata.current_rules_text.append(val)

        rpointer += 1
        if rpointer >= rlen:
            rpointer = 0

def get_changed_unlockings_type_filter(type_id: int) -> list:
    d = localdata.changed_unlockings
    drlen = localdata.CHANGED_UNLOCKINGS_R_LENGTH
    dsize = d.__len__() // drlen

    res = []

    for i in range(dsize):
        if d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_TYPE] == type_id:
            for j in range(localdata.CHANGED_UNLOCKINGS_R_LENGTH):
                res.append(d[i*drlen+j])
    return res

def get_changed_unlockings_type_filters(*type_ids: int) -> list:
    d = localdata.changed_unlockings
    drlen = localdata.CHANGED_UNLOCKINGS_R_LENGTH
    dsize = d.__len__() // drlen

    res = []

    for i in range(dsize):
        if d[i*drlen+localdata.CHANGED_UNLOCKINGS_C_TYPE] in type_ids:
            for j in range(localdata.CHANGED_UNLOCKINGS_R_LENGTH):
                res.append(d[i*drlen+j])
    return res

def update_job_and_offerings() -> bool:
    '''
    RETURNS TRUE IF YOU ARE STILL QUALIFIED FOR THE QURRENT JOB
    '''
    dj = localdata.job_offerings
    # ids offered before this update (job_offerings is saved, so this also holds across sessions)
    previously_offered = set(dj[i] for i in data_iterate_index(dj, localdata.JOB_OFFERINGS_R_LENGTH))
    dj.clear()
    # Check for job offerings
    for i in data_iterate_index(teams.data, teams.R_LENGTH):
        if teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA] != None and teams.data[i+teams.C_LAMBDA_CONDITION](*get_score_values_types_rawstr(teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA])):
            team_id = i//teams.R_LENGTH
            dj.append(team_id)
            dj.append(teams.data[i+teams.C_NAME])
            dj.append(teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA])
            dj.append(teams.data[i+teams.C_COSMETIC_PATCH_ID_UNLOCK])
            # notify only for offers that were not in the previous list
            if team_id not in previously_offered:
                localdata.job_offerings_notification = True
    # Check if you still qualified for current job
    i = localdata.current_team_id*teams.R_LENGTH
    if not (teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA] != None and teams.data[i+teams.C_LAMBDA_CONDITION](*get_score_values_types_rawstr(teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA]))):
        localdata.current_team_id = teams.NO_TEAM
        return False
    return True

SAVE_FILE = "save_data.yml"
SAVE_BACKUP_FILE = "save_data.yml.bak"

# (localdata attribute names that are persisted)
SAVE_KEYS = [
    "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings",
    "team_offerings", "current_team_id", "current_rules_text", "spawn_region", "selling_cart",
    "weapons_confiscation_cart", "weapons_storage", "job_offerings", "job_offerings_notification",
    "current_teammates", "registered_outposts", "kills_pivot_is_set", "headshots_pivot_is_set",
    "kills_pivot", "headshots_pivot", "kills_current", "headshots_current", "kills_surplus", "headshots_surplus"
]

def save_localdata_to_file() -> bool:
    '''
    Saves atomically (temp file + replace) and keeps the previous save as .bak.
    Returns True on success. Never raises, so a failing save cannot crash the game.
    '''
    import os
    try:
        data = {k: getattr(localdata, k) for k in SAVE_KEYS}
        tmp = SAVE_FILE + ".tmp"
        with open(tmp, "w") as f:
            yaml.safe_dump(data, f)
        if os.path.exists(SAVE_FILE):
            try:
                os.replace(SAVE_FILE, SAVE_BACKUP_FILE)
            except OSError:
                pass
        os.replace(tmp, SAVE_FILE)
        return True
    except Exception as e:
        print(f"WARNING: could not save ({e})")
        return False

def _read_save_file(path: str):
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        raise ValueError("save file is empty or invalid")
    return data

def load_localdata_from_file() -> bool:
    '''
    Loads the save. Falls back to the .bak file if the main file is missing/corrupt.
    Keys missing in the file keep their default value. Returns True if something was loaded.
    '''
    import os
    if localdata.skip_load:
        return False
    data = None
    for path in (SAVE_FILE, SAVE_BACKUP_FILE):
        if not os.path.exists(path):
            continue
        try:
            data = _read_save_file(path)
            if path == SAVE_BACKUP_FILE:
                print("WARNING: save_data.yml unreadable, loaded backup instead.")
            break
        except Exception as e:
            print(f"WARNING: could not read {path} ({e})")
    if data is None:
        print("No save file found, starting with a fresh state.")
        return False
    for k in SAVE_KEYS:
        if k in data:
            setattr(localdata, k, data[k])
    sync_scores_with_scoretypes()
    return True

def reset_save_data() -> None:
    '''
    Resets the running game WITHOUT any backup: deletes the save files and resets all
    in-memory data to its defaults. Afterwards the start screen has to be shown (it loads a fresh state).
    '''
    import os, importlib
    for path in (SAVE_FILE, SAVE_BACKUP_FILE):
        if os.path.exists(path):
            os.remove(path)
    skip_load = localdata.skip_load
    importlib.reload(localdata)
    localdata.skip_load = skip_load
