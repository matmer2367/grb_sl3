import localdata
import random
from gamedata import cosmetic_slots, cosmetics, scoretypes, scoretype_per_round_effects, teammates, teammates_allowed_weapontypes, teammates_clothing_colors, teams, unlocking_conditions, unlocking_types, unlocking_types_conversion_at_load, cosmetic_random_sets, unlockings_scoretable_base, items, weapon_types, weapons, temporary_values
import yaml
import os as _os
from utils.paths import app_dir
from utils.RessourcePrice import RessourcePrice
from gamedata import rebel, weapon_states, squads, weapon_attachement_types, weapon_attachements, weapon_supported_attachements, weapon_upgrade_types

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

def sync_unlocking_scoretable_with_base() -> None:
    '''
    Appends rows that exist in unlockings_scoretable_base but not in a (older) saved unlocking_scoretable.
    Randomized types are skipped so cosmetics are not re-rolled. Existing rows are never changed.
    '''
    ud = unlockings_scoretable_base.data
    urlen = unlockings_scoretable_base.R_LENGTH
    dest = localdata.unlocking_scoretable
    drlen = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    # drop old MLK rows that are not in the base table anymore (mapping of MLK levels was changed)
    base_rows = set()
    for i in range(ud.__len__() // urlen):
        base_rows.add(tuple(ud[i*urlen:i*urlen+urlen]))
    kept = []
    for i in range(dest.__len__() // drlen):
        row = tuple(dest[i*drlen:i*drlen+drlen])
        if row[1] >= unlocking_conditions.MLK_WORLD_LVL_1 and row not in base_rows:
            continue
        kept.extend(row)
    dest[:] = kept
    existing = set()
    for i in range(dest.__len__() // drlen):
        existing.add((dest[i*drlen], dest[i*drlen+1], dest[i*drlen+2], dest[i*drlen+3]))
    for i in range(ud.__len__() // urlen):
        row = (ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE], ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_CONDITION_ID],
               ud[i*urlen+unlockings_scoretable_base.C_SLOT_ID], ud[i*urlen+unlockings_scoretable_base.C_VALUE_ID])
        if unlocking_type_is_randomize_req(row[0]) or row in existing:
            continue
        if row[0] == unlocking_types.COSMETIC and row[2] == cosmetic_slots.GENDER and \
                any(r[0] == row[0] and r[2] == row[2] for r in (dest[k*drlen:k*drlen+drlen] for k in range(dest.__len__() // drlen))):
            continue  # the gender of a person (e.g. the female rebel) is never overwritten by the base row
        dest.extend(row)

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

def compute_temp_values(headshots: float, normal_kills: float) -> None:
    '''Calculates all temporary values from the headshots and the normal kills of the round.'''
    temp_values.clear()
    d = temporary_values.data
    rlen = temporary_values.R_LENGTH
    for i in range(d.__len__() // rlen):
        temp_values[d[i*rlen+temporary_values.C_CODE]] = d[i*rlen+temporary_values.C_LAMBDA](headshots, normal_kills)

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

def reload_unlocking_table_keep_identity() -> None:
    '''Rebuilds the unlocking table (new base rows, changed conditions) but keeps the permanent random cosmetics
    (face, eye color, hair, facial hair, hair color) the player already has, so the character does not change.'''
    ud = unlockings_scoretable_base.data
    urlen = unlockings_scoretable_base.R_LENGTH
    to_type = unlocking_types_conversion_at_load.data[unlocking_types_conversion_at_load.C_CONVERSION_TYPE_TO]
    old = localdata.unlocking_scoretable
    drlen = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    # (condition id, slot id) of the permanent random rows -> current value
    kept = {}
    for i in range(ud.__len__() // urlen):
        if ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_TYPE] != unlocking_types.COSMETIC_RANDOM_PERMA:
            continue
        key = (ud[i*urlen+unlockings_scoretable_base.C_UNLOCKING_CONDITION_ID], ud[i*urlen+unlockings_scoretable_base.C_SLOT_ID])
        for j in range(old.__len__() // drlen):
            if old[j*drlen] == to_type and (old[j*drlen+1], old[j*drlen+2]) == key:
                kept[key] = old[j*drlen+3]
                break
    localdata.unlocking_scoretable = []
    load_unlocking_table()
    new = localdata.unlocking_scoretable
    for j in range(new.__len__() // drlen):
        key = (new[j*drlen+1], new[j*drlen+2])
        if new[j*drlen] == to_type and key in kept and kept[key] is not None:
            new[j*drlen+3] = kept[key]

def unlock_condition_is_met(cond_id: int, unlock_index: int | None) -> bool:
    ucd = unlocking_conditions.data
    ucrlen = unlocking_conditions.R_LENGTH

    req_scoretypes_str = ucd[cond_id*ucrlen+unlocking_conditions.C_REQ_SCORETYPES]
    lambda_func = ucd[cond_id*ucrlen+unlocking_conditions.C_LAMBDA_FUNC]
    req_team = ucd[cond_id*ucrlen+unlocking_conditions.C_REQUIRED_TEAM]
    order_num = ucd[cond_id*ucrlen+unlocking_conditions.C_ORDER_NUM]

    team_fullfilled = req_team == localdata.current_team_id if req_team is not None else True
    # squad rows are only active while that squad is the current squad of the squad phase
    req_squad = unlocking_conditions.REQUIRED_SQUAD.get(cond_id)
    if req_squad is not None:
        team_fullfilled = localdata.squad_phase and req_squad == localdata.current_squad_id
    if cond_id in unlocking_conditions.SQUAD_PHASE_ONLY:
        team_fullfilled = localdata.squad_phase
    if cond_id in unlocking_conditions.REBEL_ONLY:
        team_fullfilled = localdata.rebel_active
    if cond_id in unlocking_conditions.REBEL_NETWORK_ONLY:
        team_fullfilled = localdata.rebel_active and localdata.rebel_act >= 2
    # rewards earned with the last team stay active in the squad phase (as long as their score condition holds)
    if localdata.squad_phase and cond_id in localdata.inherited_conditions:
        team_fullfilled = True
    lambda_fullfilled = lambda_func(*get_score_values_types_rawstr(req_scoretypes_str)) if req_scoretypes_str is not None else True
    if unlock_index == None:
        return team_fullfilled and lambda_fullfilled
    else:
        return team_fullfilled and lambda_fullfilled and localdata.unlockings[unlock_index+localdata.UNLOCKINGS_C_ORDER_NUM] < order_num

def _allowed_hdg_ids() -> list:
    '''All handgun (HDG) weapon ids the current job allows to use.'''
    usage = get_unlockings_filter(unlocking_types.WEAPON_USAGE_PERMISSION)
    R = localdata.UNLOCKINGS_R_LENGTH
    ids = []
    for i in range(usage.__len__() // R):
        wid = usage[i*R+localdata.UNLOCKINGS_C_SLOT_ID]
        allowed = usage[i*R+localdata.UNLOCKINGS_C_VALUE_ID]
        if allowed and weapons.data[wid*weapons.R_LENGTH+weapons.C_WEAPON_TYPE] == weapon_types.HDG and wid not in ids:
            ids.append(wid)
    return ids

def _weapon_price_total(weapon_id: int) -> int:
    return sum(RessourcePrice(weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]).dict_pricelist.values())

def get_cheapest_usable_hdg_weapon_id() -> int:
    '''Cheapest allowed handgun of the current job (ties: lower id). -1 if the job allows none.'''
    best_id = -1
    best_total = None
    for wid in _allowed_hdg_ids():
        total = _weapon_price_total(wid)
        if best_total is None or total < best_total or (total == best_total and wid < best_id):
            best_id, best_total = wid, total
    return best_id

def hdg_notice_needed() -> int:
    '''
    Returns the id of the cheapest allowed handgun if the job notice has to be shown, else -1.
    Shown when: an allowed handgun exists, the player has no working (not BROKEN) allowed handgun in the armory,
    and the cheapest allowed handgun can not be afforded with the current score.
    '''
    wid = get_cheapest_usable_hdg_weapon_id()
    if wid == -1:
        return -1
    allowed = _allowed_hdg_ids()
    S = localdata.WEAPONS_STORAGE_R_LENGTH
    for i in range(localdata.weapons_storage.__len__() // S):
        owned = localdata.weapons_storage[i*S+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
        state = localdata.weapons_storage[i*S+localdata.WEAPONS_STORAGE_C_WEAPON_STATE]
        if owned in allowed and state != weapon_states.BROKEN:
            return -1
    price = weapons.data[wid*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]
    if check_score_values_price_buyable_rawstr(price):
        return -1
    return wid

def pivots_done_next_page() -> str:
    '''Page that follows the last pivot entry: the weapon instruction after a death / lost save, else the menu.'''
    return "RMU_OPERATOR_DIED_WEAPONS" if localdata.weapons_instruction_pending else "RMU_MENUE"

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
        if wp_id in TEAMMATE_EXCLUDED_WEAPON_IDS or wp_id in teammate_rejected_weapons:
            continue
        if weapons.data[wp_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE] in allowed_weapon_types_teammates:
            res.append(wp_id)
    if res.__len__() == 0:
        return -1
    else:
        return random.choice(res)

# not part of the squads/teammates (the plain MP5 is used instead)
TEAMMATE_EXCLUDED_WEAPON_IDS = [weapons.SMG_MP5_SHD]
# weapons the player reported as not obtainable (no blueprint / not buyable in the game's shop) for the current roll
teammate_rejected_weapons = set()

def get_teammate_weapon_id_with_fallback() -> int:
    '''Teammates always get a primary weapon: allowed one if possible, else any weapon of their types (never HDG).'''
    wid = get_new_teammate_random_weapon_id()
    if wid != -1:
        return wid
    types = data_select_columns(teammates_allowed_weapontypes.data, teammates_allowed_weapontypes.R_LENGTH, teammates_allowed_weapontypes.C_TYPE_ID)
    total = weapons.data.__len__() // weapons.R_LENGTH
    candidates = [i for i in range(total) if weapons.data[i*weapons.R_LENGTH+weapons.C_WEAPON_TYPE] in types and i not in TEAMMATE_EXCLUDED_WEAPON_IDS]
    return random.choice([i for i in candidates if i not in teammate_rejected_weapons] or candidates)

def get_new_teammate_random__top_color_id():
    return random.choice(teammates_clothing_colors.data)

def roll_teammate_setup(teammate_id: int) -> None:
    '''Fixes weapon and top color of a joining teammate, so the instructions stay the same when shown again.'''
    teammate_rejected_weapons.clear()
    localdata.teammate_setups[teammate_id] = [get_teammate_weapon_id_with_fallback(), get_new_teammate_random__top_color_id()]

def reroll_teammate_weapon(teammate_id: int) -> None:
    '''The player can not get the shown weapon: the weapon is rolled again (other random weapon, never HDG).'''
    setup = get_teammate_setup(teammate_id)
    teammate_rejected_weapons.add(setup[0])
    setup[0] = get_teammate_weapon_id_with_fallback()
    save_localdata_to_file()

def get_teammate_setup(teammate_id: int) -> list:
    if teammate_id not in localdata.teammate_setups or localdata.teammate_setups[teammate_id][0] in [-1] + TEAMMATE_EXCLUDED_WEAPON_IDS:
        roll_teammate_setup(teammate_id)
    return localdata.teammate_setups[teammate_id]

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
    # unread changes stay: a recalculation must not swallow notifications the player has not seen yet
    pending_before = list(localdata.changed_unlockings)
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

    # CHECK FOR TEAMMATE HEADSETS (teammate in the team = headset is unlocked with top priority)
    for teammate_id in localdata.current_teammates:
        unlock_type = unlocking_types.COSMETIC
        slot_id = cosmetic_slots.HEADSET
        value_id = teammates.data[teammate_id*teammates.R_LENGTH+teammates.C_HEADSET_COSMETIC_ID]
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

    # Changes are found by (type, slot), not by position: positions shift when rows appear or disappear.
    # Nothing is reported on the very first calculation (no old state): otherwise everything would be "new".
    R = localdata.UNLOCKINGS_R_LENGTH
    C_TYPE = localdata.UNLOCKINGS_C_TYPE
    C_SLOT = localdata.UNLOCKINGS_C_SLOT_ID
    C_VALUE = localdata.UNLOCKINGS_C_VALUE_ID
    C_ORDER = localdata.UNLOCKINGS_C_ORDER_NUM
    new_changes = {}
    LINE_TYPES = (unlocking_types.SETTING, unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PERMA, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK)
    if unlockings_before.__len__() > 0:
        before_by_key = {}
        for i in range(unlockings_before.__len__() // R):
            b = i*R
            before_by_key[(unlockings_before[b+C_TYPE], unlockings_before[b+C_SLOT])] = (unlockings_before[b+C_VALUE], unlockings_before[b+C_ORDER])
        for i in range(localdata.unlockings.__len__() // R):
            a = i*R
            key = (localdata.unlockings[a+C_TYPE], localdata.unlockings[a+C_SLOT])
            value_after = localdata.unlockings[a+C_VALUE]
            order_after = localdata.unlockings[a+C_ORDER]
            if key in before_by_key:
                value_before, order_before = before_by_key[key]
                if value_before == value_after and (order_before == order_after or key[0] in LINE_TYPES):
                    continue  # for displayed lines only the value counts (an order change alone changes no line)
            # a buy permission that got blocked is no news (the buy notification is for newly buyable items)
            if key[0] == unlocking_types.ITEM_BUY_PERMISSION and value_after == False:
                continue
            new_changes[key] = (value_after, order_after)

    # merge: old unread changes + new ones (the newest value of a line wins)
    merged = {}
    for i in range(pending_before.__len__() // R):
        b = i*R
        merged[(pending_before[b+C_TYPE], pending_before[b+C_SLOT])] = (pending_before[b+C_VALUE], pending_before[b+C_ORDER])
    merged.update(new_changes)
    current = {}
    for i in range(localdata.unlockings.__len__() // R):
        a = i*R
        current[(localdata.unlockings[a+C_TYPE], localdata.unlockings[a+C_SLOT])] = (localdata.unlockings[a+C_VALUE], localdata.unlockings[a+C_ORDER])
    for key, (c_value, c_order) in merged.items():
        if key in current:
            c_value, c_order = current[key]  # always show the line as it is now
        localdata.changed_unlockings.extend([key[0], key[1], c_value, c_order])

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

def switch_previous_value(type_id: int, slot_id: int, new_value: int):
    '''Value the other character had for this slot (-1 = nothing), or None if the row is not a result of a character switch.'''
    e = localdata.switch_previous.get(f"{type_id},{slot_id}")
    if e is None or e[1] != new_value:
        return None
    return e[0]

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

def mark_changed_unlockings_read(type_id: int) -> None:
    '''Removes only the changed entries of this one type (e.g. the buy notification). All other entries stay.'''
    d = localdata.changed_unlockings
    drlen = localdata.CHANGED_UNLOCKINGS_R_LENGTH
    kept = []
    for i in range(d.__len__() // drlen):
        row = d[i*drlen:i*drlen+drlen]
        if row[localdata.CHANGED_UNLOCKINGS_C_TYPE] != type_id:
            kept.extend(row)
    d[:] = kept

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
    if localdata.squad_phase or localdata.teams_destroyed:
        # the old jobs are gone in the squad phase (squads are handled by RMU_SQUAD_SELECT) and after a raid without squad
        localdata.job_offerings.clear()
        localdata.current_team_id = teams.NO_TEAM
        return True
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

# SQUAD PHASE (see gamedata/squads.py)
def squad_condition_is_met(squad_id: int) -> bool:
    i = squad_id*squads.R_LENGTH
    return bool(squads.data[i+squads.C_LAMBDA_CONDITION](*get_score_values_types_rawstr(squads.data[i+squads.C_REQUIRED_SCORETYPES])))

def squad_name(squad_id: int) -> str:
    return squads.data[squad_id*squads.R_LENGTH+squads.C_NAME]

def get_joinable_squad_ids() -> list:
    '''Alive squads whose requirement is met. If none of the alive squads qualifies, all alive squads are open
    (otherwise a surviving player could get stuck after a death reset the per-life scores).'''
    alive = list(localdata.squads_alive)
    met = [sid for sid in alive if squad_condition_is_met(sid)]
    return met if (met or not localdata.squad_phase) else alive

def squad_phase_is_reachable() -> bool:
    '''High MLK or AS and at least one squad whose requirement is met.'''
    high = max(get_score_value("MLK") or 0, get_score_value("AS") or 0) >= squads.HIGH_SCORE_THRESHOLD
    return high and any(squad_condition_is_met(i) for i in range(squads.data.__len__() // squads.R_LENGTH))

def raid_can_be_delayed() -> bool:
    '''Delaying only makes sense before the raid happened.'''
    return not localdata.teams_destroyed and not localdata.squad_phase

def raid_chance() -> float:
    '''Quiet players (low BR) are found less often than loud ones.'''
    br = min(max(get_score_value("BR") or 0, 0), squads.BR_LOUD)
    return squads.RAID_CHANCE_QUIET + (squads.RAID_CHANCE - squads.RAID_CHANCE_QUIET) * br / squads.BR_LOUD

def buy_raid_cover(price: str, reports: int) -> bool:
    '''Pays the price and delays the raid for the next reports. False if it is not possible (or not affordable).'''
    if not raid_can_be_delayed() or not check_score_values_price_buyable_rawstr(price):
        return False
    subtract_from_scores_rawstr(price)
    localdata.cover_reports = min(localdata.cover_reports + reports, squads.MAX_COVER_REPORTS)
    save_localdata_to_file()
    return True

def skell_raid_roll(consume_cover: bool = True) -> bool:
    '''Skell Tech raid: triggered once CV, MLK or AS is high enough (see squads.py). Never in the squad phase.
    Bought cover (LAY LOW / COVER TRACKS) blocks the raid for some reports.'''
    if localdata.rebel_active or localdata.squad_phase or localdata.teams_destroyed:
        # the raid happens only once; after it a squad contacts the player (see squad_contact_due)
        return False
    top = max((get_score_value("CV") or 0), (get_score_value("MLK") or 0), (get_score_value("AS") or 0))
    if top < squads.RAID_SCORE_THRESHOLD:
        return False
    if localdata.cover_reports > 0:
        if consume_cover:
            localdata.cover_reports -= 1
        return False
    return random.random() < raid_chance()

def squad_contact_due() -> bool:
    '''After the raid without squad: as soon as a squad would take the player in, it contacts him (no dice).'''
    return not localdata.rebel_active and localdata.teams_destroyed and not localdata.squad_phase and squad_phase_is_reachable()

def squad_hint_roll() -> bool:
    '''Chance for the story how the player hears about the squads (after the raid, once per life, MLK is enough).'''
    if localdata.rebel_active or not localdata.teams_destroyed or localdata.squad_phase or localdata.squad_hint_seen:
        return False
    if (get_score_value("MLK") or 0) < squads.HINT_MLK_THRESHOLD:
        return False
    return random.random() < squads.HINT_CHANCE

def _ramp_chance(value: int, start: int, full: int, near: int, c_start: float, c_max: float) -> float:
    '''0 below start, rising linearly to c_max at full, then approaching 100 % without ever reaching it:
    every (near - full) points close 90 % of the remaining gap.'''
    if value < start:
        return 0.0
    if value < full:
        return c_start + (value - start) / max(1, full - start) * (c_max - c_start)
    return 1.0 - (1.0 - c_max) * 0.1 ** ((value - full) / max(1, near - full))

def rebel_chance() -> float:
    '''5 % at CV 1000, rising linearly to 50 % at CV 3000, then approaching 100 % (95 % at CV 4000, never 100 %).'''
    ch = _ramp_chance(get_score_value("CV") or 0, rebel.REBEL_CV_THRESHOLD, rebel.REBEL_CV_FULL, rebel.REBEL_CV_NEAR,
                      rebel.REBEL_CHANCE_START, rebel.REBEL_CHANCE_MAX)
    if localdata.rebel_cooldown > 0:
        # the rebel died recently: the chance for a new one is damped and recovers report by report
        done = 1 - localdata.rebel_cooldown / rebel.REBEL_COOLDOWN_REPORTS
        ch *= rebel.REBEL_COOLDOWN_MIN + (1 - rebel.REBEL_COOLDOWN_MIN) * done
    return ch

def rebel_roll() -> bool:
    '''The awakening of the civilian (once). Only while the squad operative is played.'''
    if localdata.rebel_unlocked or localdata.rebel_active or localdata.rebel_retired:
        return False
    hit = random.random() < rebel_chance()
    if localdata.rebel_cooldown > 0:
        localdata.rebel_cooldown -= 1   # one report passed
    if hit:
        localdata.rebel_unlocked = True
    save_localdata_to_file()
    return hit

def rebel_act_page() -> str | None:
    '''Next story act of the rebel (hunted -> network -> finale, each once per rebel life). Page name or None.'''
    if not localdata.rebel_active:
        return None
    act = localdata.rebel_act
    lb = get_score_value("LB") or 0
    mlk = get_score_value("MLK") or 0
    if act == 0:
        ch, page = _ramp_chance(lb, rebel.HUNTED_LB_THRESHOLD, rebel.HUNTED_LB_FULL, rebel.HUNTED_LB_NEAR, rebel.HUNTED_CHANCE_START, rebel.HUNTED_CHANCE_MAX), "RMU_REBEL_HUNTED"
    elif act == 1:
        ch, page = _ramp_chance(mlk, rebel.NETWORK_MLK_THRESHOLD, rebel.NETWORK_MLK_FULL, rebel.NETWORK_MLK_NEAR, rebel.NETWORK_CHANCE_START, rebel.NETWORK_CHANCE_MAX), "RMU_REBEL_NETWORK"
    elif act == 2:
        ch, page = _ramp_chance(lb, rebel.FINALE_LB_THRESHOLD, rebel.FINALE_LB_FULL, rebel.FINALE_LB_NEAR, rebel.FINALE_CHANCE_START, rebel.FINALE_CHANCE_MAX), "RMU_REBEL_FINALE"
    else:
        return None
    return page if random.random() < ch else None

def rebel_hunted_apply() -> None:
    '''Act 1: Skell Tech destroys part of the resources of the rebel. He survives.'''
    for t in ("CL", "CNTR", "TCH"):
        v = get_score_value(t) or 0
        set_score(t, int(v * (1 - rebel.HUNTED_LOSS_FRACTION)))
    localdata.rebel_act = 1
    compute_scores()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def rebel_network_apply() -> None:
    '''Act 2: the rebel joins a resistance cell, drone and night vision are unlocked for him.'''
    localdata.rebel_act = 2
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def generate_squad() -> dict:
    '''A new, procedurally generated squad (random name, requirement, partner and lore). Not yet registered.'''
    taken = {squads.data[i*squads.R_LENGTH+squads.C_NAME] for i in range(len(squads.data)//squads.R_LENGTH)}
    for _ in range(100):
        name = f"{random.choice(squads.GEN_ADJECTIVES)} {random.choice(squads.GEN_NOUNS)}"
        if name not in taken:
            break
    lo, hi, step = squads.GEN_THRESHOLDS
    codes = random.sample(squads.GEN_CODES, random.choice([1, 2]))
    return {
        "name": name,
        "codes": codes,
        "thr": [random.randrange(lo, hi + 1, step) for _ in codes],
        "lore": random.choice(squads.GEN_LORE),
        "teammate": random.randrange(len(teammates.data) // teammates.R_LENGTH),
    }

def register_generated_squads() -> None:
    squads.register_generated(localdata.generated_squads)

def found_generated_squad(spec: dict | None = None) -> str:
    '''Founds a new squad: it exists for every operative that has (or will get) a squad phase. Returns its name.'''
    spec = spec or generate_squad()
    localdata.generated_squads.append(spec)
    register_generated_squads()
    sid = len(squads.data) // squads.R_LENGTH - 1
    # the operative that is not played right now is in the stash
    st = localdata.rebel_stash
    if localdata.rebel_active and st and st.get("squad_phase"):
        st.setdefault("squads_alive", []).append(sid)
    elif not localdata.rebel_active and localdata.squad_phase:
        localdata.squads_alive.append(sid)
    save_localdata_to_file()
    return spec["name"]

def rebel_finale_apply(spec: dict | None = None) -> str:
    '''Act 3: the rebel founds a new squad. Returns its name. The rebel is retired afterwards (rebel_retire).'''
    localdata.rebel_act = 3
    return found_generated_squad(spec)

def _base_cosmetic_rows(t: list):
    R = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    for i in range(0, len(t), R):
        if t[i] == unlocking_types.COSMETIC and t[i+1] == unlocking_conditions.BASE:
            yield i

def inherit_rebel_look() -> bool:
    '''The person joining the squad the rebel founded IS the rebel: he takes over the saved look (once).'''
    saved = dict(localdata.rebel_inherited_look)
    if not saved:
        return False
    t = localdata.unlocking_scoretable
    for i in _base_cosmetic_rows(t):
        if t[i+2] in saved:
            t[i+3] = saved[t[i+2]]
    localdata.rebel_inherited_look = []
    return True

def rebel_retire() -> bool:
    '''The rebel is not played any more: back to the operative (call while the rebel is active). Returns True if switched.'''
    if not localdata.rebel_active:
        return False
    # the look of the rebel (he is played now) is kept for the next new squad person
    localdata.rebel_inherited_look = [[localdata.unlocking_scoretable[i+2], localdata.unlocking_scoretable[i+3]]
                                      for i in _base_cosmetic_rows(localdata.unlocking_scoretable)]
    switch_character()
    localdata.rebel_stash = {}
    localdata.rebel_unlocked = False
    localdata.rebel_retired = True
    save_localdata_to_file()
    return True

def rebel_died() -> None:
    '''The rebel dies while the operative lives: back to the operative, a new rebel can awaken later
    (with a damped chance that recovers over the next reports).'''
    switch_character()
    localdata.rebel_stash = {}
    localdata.rebel_unlocked = False
    localdata.rebel_cooldown = rebel.REBEL_COOLDOWN_REPORTS
    save_localdata_to_file()

# state that belongs to one character (everything else, like the round number, is shared)
PERSONA_KEYS = [
    "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings",
    "team_offerings", "current_team_id", "current_rules_text", "selling_cart",
    "weapons_confiscation_cart", "weapons_storage", "job_offerings", "job_offerings_notification",
    "current_teammates", "registered_outposts", "bivouac_region", "kills_pivot_is_set", "headshots_pivot_is_set",
    "kills_pivot", "headshots_pivot", "kills_current", "headshots_current", "kills_surplus", "headshots_surplus",
    "cqc_current", "cqc_pivot", "cqc_pivot_is_set",
    "squad_phase", "squads_alive", "current_squad_id", "teams_destroyed", "captures", "squad_hint_seen",
    "cover_reports", "teammate_setups", "inherited_conditions", "rebel_act", "spawn_region", "switch_previous",
]

def _fresh_persona() -> None:
    '''Empty state of a new person (same reset as after a real death).'''
    localdata.bivouac_region = -1
    for k in ("job_offerings", "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings",
              "team_offerings", "current_rules_text", "selling_cart", "current_teammates",
              "weapons_confiscation_cart", "weapons_storage", "registered_outposts", "squads_alive",
              "inherited_conditions"):
        setattr(localdata, k, [])
    localdata.teammate_setups = {}
    localdata.switch_previous = {}
    localdata.job_offerings_notification = False
    localdata.kills_pivot_is_set = localdata.headshots_pivot_is_set = localdata.cqc_pivot_is_set = False
    localdata.kills_pivot = localdata.headshots_pivot = localdata.kills_current = localdata.headshots_current = 0
    localdata.kills_surplus = localdata.headshots_surplus = 0
    localdata.cqc_current = localdata.cqc_pivot = 0
    localdata.current_team_id = teams.NO_TEAM
    localdata.squad_phase = False
    localdata.teams_destroyed = False
    localdata.captures = 0
    localdata.rebel_act = 0
    localdata.cover_reports = 0
    localdata.squad_hint_seen = False
    localdata.current_squad_id = -1

def _random_from_set(set_id: int) -> int:
    d = cosmetic_random_sets.data
    r = cosmetic_random_sets.R_LENGTH
    vals = [d[i*r+cosmetic_random_sets.C_COSMETIC_VALUE] for i in range(d.__len__() // r) if d[i*r+cosmetic_random_sets.C_SET_ID] == set_id]
    return random.choice(vals)

def make_current_person_female() -> None:
    '''Turns the (freshly created) look of the current person female: gender, face and hair from the female sets, no facial hair.'''
    t = localdata.unlocking_scoretable
    R = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    for i in range(0, t.__len__(), R):
        slot = t[i+2]
        if t[i] != unlocking_types.COSMETIC or t[i+1] != unlocking_conditions.BASE:
            continue
        if slot == cosmetic_slots.GENDER:
            t[i+3] = cosmetics.GENDER_FEMALE
        elif slot == cosmetic_slots.FACE:
            t[i+3] = _random_from_set(cosmetic_random_sets.SET_FEMALE_FACE)
        elif slot == cosmetic_slots.HAIR:
            t[i+3] = _random_from_set(cosmetic_random_sets.SET_HAIR_FEMALE)
        elif slot == cosmetic_slots.FACIAL_HAIR:
            t[i+3] = cosmetics.FACIAL_HAIR_NONE

def current_person_gender_text(table=None) -> str:
    '''"FEMALE" or "MALE": the gender the player must pick in the character creator for the person owning the table
    (default: the current person).'''
    t = localdata.unlocking_scoretable if table is None else table
    R = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    for i in range(0, t.__len__(), R):
        if t[i] == unlocking_types.COSMETIC and t[i+1] == unlocking_conditions.BASE and t[i+2] == cosmetic_slots.GENDER:
            return "FEMALE" if t[i+3] == cosmetics.GENDER_FEMALE else "MALE"
    return "MALE"

def teleport_target() -> int:
    '''Region id of the bivouac the current person has to be teleported to: the bivouac where he was left when the
    player switched away, otherwise his spawn region.'''
    return localdata.bivouac_region if localdata.bivouac_region >= 0 else localdata.spawn_region

def teleport_text() -> str:
    from gamedata import region
    rid = teleport_target()
    rname = region.data[rid*region.R_LENGTH+region.C_NAME].upper()
    if localdata.current_region == rid:
        return f"You already stand in region {rname}: use a bivouac there."
    return f"Teleport to a bivouac in region {rname}."

def switch_character() -> bool:
    '''Swaps the played character (squad operative <-> rebel civilian). Returns True if a NEW person was created
    (the kill pivots must be entered), False if a saved character continues.
    Cosmetics/settings that differ from the left person show up as pending changes in the updates pages.'''
    import copy
    # the person we leave stays at a bivouac in the region the player is in right now
    if localdata.current_region >= 0:
        localdata.bivouac_region = localdata.current_region
    old_stash = localdata.rebel_stash
    new_persona = bool(not old_stash)
    current = {k: copy.deepcopy(getattr(localdata, k)) for k in PERSONA_KEYS}
    if new_persona:
        _fresh_persona()
        # the rebel starts where the settlements of the people are
        localdata.spawn_region = random.choice(rebel.REBEL_SPAWN_REGIONS)
    else:
        for k in PERSONA_KEYS:
            # stashes saved by older versions may lack newer keys -> keep the fresh default
            if k in old_stash:
                setattr(localdata, k, copy.deepcopy(old_stash[k]))
            elif k == "switch_previous":
                localdata.switch_previous = {}
    localdata.rebel_stash = current
    localdata.rebel_active = not localdata.rebel_active
    if new_persona:
        load_score()
        reset_score_preound_valid()
        reset_score_surpluses()
        load_unlocking_table()
        if localdata.rebel_active and random.random() < 0.5:
            make_current_person_female()
        update_job_and_offerings()
    sync_scores_with_scoretypes()
    sync_unlocking_scoretable_with_base()
    update_job_and_offerings()
    unblock_unlockings()
    # both persons live in the same world: the world parameters are taken over from the person we just left
    from gamedata import settings
    WP = range(settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE + 1)
    Rr = localdata.UNLOCKINGS_R_LENGTH
    ou = current["unlockings"]
    world = {ou[i+localdata.UNLOCKINGS_C_SLOT_ID]: ou[i+localdata.UNLOCKINGS_C_VALUE_ID] for i in range(0, len(ou), Rr)
             if ou[i+localdata.UNLOCKINGS_C_TYPE] == unlocking_types.SETTING and ou[i+localdata.UNLOCKINGS_C_SLOT_ID] in WP}
    for i in range(0, len(localdata.unlockings), Rr):
        if localdata.unlockings[i+localdata.UNLOCKINGS_C_TYPE] == unlocking_types.SETTING and localdata.unlockings[i+localdata.UNLOCKINGS_C_SLOT_ID] in world:
            localdata.unlockings[i+localdata.UNLOCKINGS_C_VALUE_ID] = world[localdata.unlockings[i+localdata.UNLOCKINGS_C_SLOT_ID]]
    ch = localdata.changed_unlockings
    keep = []
    for i in range(0, len(ch), Rr):
        if not (ch[i+localdata.UNLOCKINGS_C_TYPE] == unlocking_types.SETTING and ch[i+localdata.UNLOCKINGS_C_SLOT_ID] in WP):
            keep.extend(ch[i:i+Rr])
    localdata.changed_unlockings = keep
    # for every notification type: only what really differs from the person we just left is pending (the game still shows that person's setup)
    R = localdata.UNLOCKINGS_R_LENGTH
    C_T, C_S, C_V = localdata.UNLOCKINGS_C_TYPE, localdata.UNLOCKINGS_C_SLOT_ID, localdata.UNLOCKINGS_C_VALUE_ID
    old_u, old_c = current["unlockings"], current["changed_unlockings"]
    old_applied = {(old_u[i+C_T], old_u[i+C_S], old_u[i+C_V]) for i in range(0, len(old_u), R)}
    pending = {(localdata.changed_unlockings[i], localdata.changed_unlockings[i+1]) for i in range(0, len(localdata.changed_unlockings), R)}
    old_values = {(old_u[i+C_T], old_u[i+C_S]): old_u[i+C_V] for i in range(0, len(old_u), R)}
    for i in range(0, len(localdata.unlockings), R):
        t, sl, v = localdata.unlockings[i+C_T], localdata.unlockings[i+C_S], localdata.unlockings[i+C_V]
        if t in (unlocking_types.WEAPON_BUY_PERMISSION, unlocking_types.WEAPON_USAGE_PERMISSION, unlocking_types.WEAPON_ATTACHEMENT_PERSMISSON):
            continue   # no update line in the menu for these
        if t == unlocking_types.SETTING and sl in WP:
            continue   # shared world
        if (t, sl) in pending:
            continue
        if (t, sl, v) in old_applied:
            continue
        localdata.changed_unlockings.extend(localdata.unlockings[i:i+R])
        localdata.switch_previous[f"{t},{sl}"] = [old_values.get((t, sl), -1), v]
    update_rules_text()
    save_localdata_to_file()
    return new_persona

def next_page_after_round(default: str, consume_cover: bool = True) -> str:
    '''Page after a report / game start: the raid page if the raid happens, the squad contact if it is due, otherwise the default.'''
    if default == "RMU_MENUE":
        if squad_contact_due():
            from pages.page_data import RMU_SKELL_RAID
            RMU_SKELL_RAID.step = RMU_SKELL_RAID.CONTACT_STEP   # skips the raid story, goes on with the squads
            return "RMU_SKELL_RAID"
        if skell_raid_roll(consume_cover):
            return "RMU_SKELL_RAID"
        if squad_hint_roll():
            return "RMU_SQUAD_HINT"
        if rebel_roll():
            return "RMU_REBEL_STORY"
        act_page = rebel_act_page()
        if act_page:
            return act_page
    return default

def start_page_after_load() -> str:
    '''Page after the game start: squad choice if a squad is missing, else maybe the raid, else the menu.'''
    if localdata.squad_phase and localdata.current_squad_id == -1:
        return "RMU_SQUAD_SELECT"
    return next_page_after_round("RMU_MENUE", consume_cover=False)

def reroll_player_skin() -> None:
    '''New random skin: the random cosmetics are drawn again, the changes are reported as pending cosmetics.'''
    localdata.unlocking_scoretable = []
    load_unlocking_table()
    unblock_unlockings()
    save_localdata_to_file()

def remember_team_rewards() -> None:
    '''Remembers the team-bound reward conditions (upgrades, no team bases) of the current team for the squad phase.'''
    team = localdata.current_team_id
    if team == teams.NO_TEAM:
        return
    ucd = unlocking_conditions.data
    L = unlocking_conditions.R_LENGTH
    ids = []
    for c in range(ucd.__len__() // L):
        if ucd[c*L+unlocking_conditions.C_REQUIRED_TEAM] == team and ucd[c*L+unlocking_conditions.C_LAMBDA_FUNC] is not None:
            ids.append(c)
    localdata.inherited_conditions = ids

def get_inherited_rewards_line() -> str:
    '''Squad phase: one line telling that rewards of the last team are still active (empty if there are none).'''
    ids = localdata.inherited_conditions
    if not localdata.squad_phase or not ids:
        return ""
    ucd = unlocking_conditions.data
    L = unlocking_conditions.R_LENGTH
    team = ucd[ids[0]*L+unlocking_conditions.C_REQUIRED_TEAM]
    name = teams.data[team*teams.R_LENGTH+teams.C_NAME].upper()
    active = sum(1 for c in ids if unlock_condition_is_met(c, None))
    return f"INHERITED FROM [{name}]: {active} OF {ids.__len__()} REWARDS ACTIVE\n"

def dissolve_team_after_raid() -> None:
    '''Raid without squad: the group the player worked for was arrested, the current team is gone.'''
    localdata.teams_destroyed = True
    remember_team_rewards()
    localdata.current_team_id = teams.NO_TEAM
    localdata.current_teammates.clear()
    update_job_and_offerings()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def start_squad_phase() -> None:
    localdata.squad_phase = True
    remember_team_rewards()
    localdata.squads_alive = list(range(squads.data.__len__() // squads.R_LENGTH))
    localdata.current_squad_id = -1
    localdata.current_team_id = teams.NO_TEAM
    localdata.current_teammates.clear()
    update_job_and_offerings()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def join_squad(squad_id: int) -> None:
    localdata.current_squad_id = squad_id
    if squad_id >= squads.BASE_ROWS and localdata.rebel_inherited_look:
        inherit_rebel_look()  # the founder of this squad: the player recognizes the rebel he played before
    # permafriend: stays with the player (not removed after a round)
    localdata.current_teammates[:] = [squads.data[squad_id*squads.R_LENGTH+squads.C_TEAMMATE_ID]]
    roll_teammate_setup(localdata.current_teammates[0])
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def squad_destroyed() -> None:
    '''The player died in the squad phase: Skell Tech wipes out the squad.'''
    if localdata.current_squad_id in localdata.squads_alive:
        localdata.squads_alive.remove(localdata.current_squad_id)
    localdata.current_squad_id = -1
    localdata.current_teammates.clear()

SAVE_FILE = _os.path.join(app_dir(), "save_data.yml")
SAVE_BACKUP_FILE = _os.path.join(app_dir(), "save_data.yml.bak")

# (localdata attribute names that are persisted)
SAVE_KEYS = [
    "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings",
    "team_offerings", "current_team_id", "current_rules_text", "spawn_region", "selling_cart",
    "weapons_confiscation_cart", "weapons_storage", "job_offerings", "job_offerings_notification",
    "current_teammates", "registered_outposts", "bivouac_region", "kills_pivot_is_set", "headshots_pivot_is_set",
    "kills_pivot", "headshots_pivot", "kills_current", "headshots_current", "kills_surplus", "headshots_surplus", "cqc_current", "cqc_pivot", "cqc_pivot_is_set",
    "cosmetic_id_version", "round_number",
    "squad_phase", "squads_alive", "current_squad_id", "teams_destroyed", "captures", "squad_hint_seen", "cover_reports", "teammate_setups", "inherited_conditions",
    "generated_squads", "rebel_inherited_look", "rebel_retired", "rebel_cooldown", "rebel_unlocked", "rebel_active", "rebel_stash", "rebel_act", "switch_previous", "current_region"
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

def migrate_cosmetic_ids_to_current_version() -> None:
    '''
    Version 1 -> 2: HEADSET_REVISION_COMCENTER2 was inserted at ID 329, every cosmetic ID >= 329 moved by +1.
    Shifts the stored cosmetic values (not the slots, conditions or orders) of the saved tables.
    '''
    shift_from = cosmetics.HEADSET_REVISION_COMCENTER2
    cosmetic_types = (unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PERMA, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK)

    def shift_values(d: list, rlen: int, c_type: int, c_value: int) -> None:
        for i in range(d.__len__() // rlen):
            if d[i*rlen+c_type] in cosmetic_types and d[i*rlen+c_value] >= shift_from:
                d[i*rlen+c_value] += 1

    shift_values(localdata.unlocking_scoretable, localdata.UNLOCKING_SCORETABLE_R_LENGTH,
                 localdata.UNLOCKING_SCORETABLE_C_TYPE, localdata.UNLOCKING_SCORETABLE_C_VALUE_ID)
    shift_values(localdata.unlockings, localdata.UNLOCKINGS_R_LENGTH,
                 localdata.UNLOCKINGS_C_TYPE, localdata.UNLOCKINGS_C_VALUE_ID)
    shift_values(localdata.changed_unlockings, localdata.CHANGED_UNLOCKINGS_R_LENGTH,
                 localdata.CHANGED_UNLOCKINGS_C_TYPE, localdata.CHANGED_UNLOCKINGS_C_VALUE_ID)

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
    # must run before the sync: rows appended by the sync already use the new IDs
    if data.get("cosmetic_id_version", 1) < localdata.COSMETIC_ID_VERSION:
        migrate_cosmetic_ids_to_current_version()
        localdata.cosmetic_id_version = localdata.COSMETIC_ID_VERSION
    register_generated_squads()
    sync_scores_with_scoretypes()
    sync_unlocking_scoretable_with_base()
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
    register_generated_squads()


STANDARD_ATTACHMENT_LINES = [
    "[MUZZLE]: STANDARD MUZZLE",
    "[RAILS]: RAIL COVER",
    "[SCOPES]: BUILT-IN IRONSIGHT / FOLDING IRONSIGHT",
    "[UNDERBARRELS]: UNDERBARREL RAIL",
    "[MAGAZINES]: STANDARD MAGAZINE",
]

def get_weapon_attachment_lines(weapon_id: int, assault_lvl: int = 0, accuracy_lvl: int = 0, stealth_lvl: int = 0) -> list:
    '''
    Attachments the player has to equip for a weapon with the given upgrade levels
    (same result as the retrieve screen in the weapon inventory; 0/0/0 = fresh weapon).
    Weapons without attachment data get the standard attachments.
    '''
    rows = data_filter(weapon_supported_attachements.data, weapon_supported_attachements.R_LENGTH, weapon_supported_attachements.C_WEAPON_ID, weapon_id) if weapon_id >= 0 else []
    if rows.__len__() == 0:
        return list(STANDARD_ATTACHMENT_LINES)
    levels = {weapon_upgrade_types.ASSAULT: assault_lvl, weapon_upgrade_types.ACCURACY: accuracy_lvl, weapon_upgrade_types.STEALTH: stealth_lvl}
    best = {}  # attachement type id -> (order, attachement id)
    for v in data_iterate_set(rows, weapon_supported_attachements.R_LENGTH):
        at_type = v[weapon_supported_attachements.C_ATTACHEMENT_TYPE]
        order = v[weapon_supported_attachements.C_UPGRADE_ORDER_NUM]
        if levels.get(v[weapon_supported_attachements.C_UPGRADE_TYPE], 0) >= v[weapon_supported_attachements.C_UPGRADE_LVL_TO_REACH] and best.get(at_type, (-1,))[0] < order:
            best[at_type] = (order, v[weapon_supported_attachements.C_ATTACHEMENT_ID])
    lines = []
    for at_type in sorted(best):
        tname = weapon_attachement_types.data[at_type*weapon_attachement_types.R_LENGTH+weapon_attachement_types.C_NAME]
        aname = weapon_attachements.data[best[at_type][1]*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME]
        lines.append(f"[{tname.upper()}]: {aname.upper()}")
    return lines
