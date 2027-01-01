import localdata
import copy
import random
import math
from gamedata import cosmetic_slots, cosmetics, scoretypes, scoretype_per_round_effects, teammates, teammates_allowed_weapontypes, teammates_clothing_colors, teams, unlocking_conditions, unlocking_types, unlocking_types_conversion_at_load, cosmetic_random_sets, unlockings_scoretable_base, items, weapon_types, weapons, temporary_values
import yaml
import os as _os
from utils.paths import app_dir
from utils.RessourcePrice import RessourcePrice
from gamedata import own_firms as tf
from gamedata import buyers, rebel, weapon_states, squads, weapon_attachement_types, weapon_attachements, weapon_supported_attachements, weapon_upgrade_types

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

def get_score_overview_all_string() -> str:
    codes = [scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_CODE] for i in range(scoretypes.data.__len__() // scoretypes.R_LENGTH)]
    return "CURRENT SCORE: [" + ",".join(f"{c}:{get_score_value(c) or 0}" for c in codes) + "]"

def get_score_overview_death_screen_string() -> str:
    return f"CURRENT SCORE: [MED:{get_score_value('MED')}]"

# Where the surpluses of this report come from: [(label, score code, value)]. Not saved (display only).
score_sources = []

def add_score_surplus(type: str, num: int, source: str = "") -> None:
    d = localdata.score_surpluses
    rlen = localdata.SCORE_SURPLUS_R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        if d[i*rlen+localdata.SCORE_SURPLUS_C_TYPE_CODE] == type:
            if scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_IS_COMPUTED]:
                return
            d[i*rlen+localdata.SCORE_SURPLUS_C_NUM_VALUE] += int(num)
            if type == "LB" and localdata.rebel_active and int(num) > 0:
                localdata.rebel_lb += int(num)   # story progress of the rebel: not reset by the sales
            if source and int(num) != 0:
                score_sources.append((source, type, int(num)))
            return

def get_score_surplus_value(type: str) -> int:
    d = localdata.score_surpluses
    rlen = localdata.SCORE_SURPLUS_R_LENGTH
    for i in range(d.__len__() // rlen):
        if d[i*rlen+localdata.SCORE_SURPLUS_C_TYPE_CODE] == type:
            return d[i*rlen+localdata.SCORE_SURPLUS_C_NUM_VALUE]
    return 0

def add_surpluses_to_scores():
    ds = localdata.score
    dsrlen = localdata.SCORE_R_LENGTH
    dssize = ds.__len__() // dsrlen

    dss = localdata.score_surpluses

    for i in range(dssize):
        ds[i*dsrlen+localdata.SCORE_C_NUM_VALUE] += dss[i*dsrlen+localdata.SCORE_SURPLUS_C_NUM_VALUE]

def reset_score_surpluses():
    score_sources.clear()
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

COSMETIC_KEY_FACTOR = 10000

def is_weapon_owned(wid: int) -> bool:
    return wid not in localdata.not_owned_weapons

HUMAN_BODY_SLOTS = (0, 1, 2, 3, 4, 5)   # gender, face, eyecolor, hair, facial hair, hair color: part of the person, not an item

def is_tracked_cosmetic_slot(slot_id: int) -> bool:
    return slot_id not in HUMAN_BODY_SLOTS

def is_always_available_cosmetic(value_id: int) -> bool:
    from gamedata import cosmetics
    return cosmetics.data[value_id*cosmetics.R_LENGTH+cosmetics.C_NAME].lower() in ("none", "default")

def is_cosmetic_owned(slot_id: int, value_id: int) -> bool:
    return slot_id*COSMETIC_KEY_FACTOR+value_id not in localdata.not_owned_cosmetics

def missing_blueprints_for_conditions(cond_ids) -> tuple:
    '''(weapon names, cosmetic names) that the given conditions grant but the player has not unlocked in the game yet.'''
    from utils import weapon_list
    cond_ids = set(cond_ids)
    usbd = localdata.unlocking_scoretable
    rl = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    weps, cosm = [], []
    for i in range(usbd.__len__() // rl):
        if usbd[i*rl+localdata.UNLOCKING_SCORETABLE_C_CONDITION_ID] not in cond_ids:
            continue
        t = usbd[i*rl+localdata.UNLOCKING_SCORETABLE_C_TYPE]
        slot = usbd[i*rl+localdata.UNLOCKING_SCORETABLE_C_SLOT_ID]
        val = usbd[i*rl+localdata.UNLOCKING_SCORETABLE_C_VALUE_ID]
        if t in (unlocking_types.WEAPON_BUY_PERMISSION, unlocking_types.WEAPON_USAGE_PERMISSION):
            if val is True and not is_weapon_owned(slot):
                n = weapon_list.get_name(slot)
                if n not in weps:
                    weps.append(n)
        elif t == unlocking_types.COSMETIC and not is_cosmetic_owned(slot, val):
            if not is_tracked_cosmetic_slot(slot) or is_always_available_cosmetic(val):
                continue
            n = cosmetics.data[val*cosmetics.R_LENGTH+cosmetics.C_NAME]
            if n not in cosm:
                cosm.append(n)
    return weps, cosm

def missing_blueprints_for_squad(squad_id: int) -> tuple:
    return missing_blueprints_for_conditions([c for c, s in unlocking_conditions.REQUIRED_SQUAD.items() if s == squad_id])

def missing_blueprints_for_team(team_id: int) -> tuple:
    d, R = unlocking_conditions.data, unlocking_conditions.R_LENGTH
    return missing_blueprints_for_conditions([c for c in range(d.__len__() // R) if d[c*R+unlocking_conditions.C_REQUIRED_TEAM] == team_id])

def blueprint_warning_str(missing: tuple, indent: str = "    ") -> str:
    weps, cosm = missing
    out = ""
    if weps:
        out += f"{indent}UNLOCK THE BLUEPRINTS IN THE GAME FIRST - WEAPONS: {', '.join(weps)}\n"
    if cosm:
        out += f"{indent}UNLOCK IN THE GAME FIRST - COSMETICS: {', '.join(cosm)}\n"
    return out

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
    # squad progression: squad (or any / generated squads) AND enough survived reports with the current squad
    stage_req = unlocking_conditions.SQUAD_STAGE_REQUIRED.get(cond_id)
    if stage_req is not None:
        st_squad, st_reports = stage_req
        if st_squad is None:
            squad_ok = True
        elif st_squad == -1:
            squad_ok = localdata.current_squad_id >= squads.BASE_ROWS
        else:
            squad_ok = localdata.current_squad_id == st_squad
        team_fullfilled = localdata.squad_phase and squad_ok and localdata.squad_reports >= st_reports
    if cond_id in unlocking_conditions.REBEL_ONLY:
        team_fullfilled = localdata.rebel_active
    if cond_id in unlocking_conditions.REBEL_NETWORK_ONLY:
        team_fullfilled = localdata.rebel_active and localdata.rebel_act >= 2
    no_team = localdata.current_team_id == teams.NO_TEAM
    if cond_id in unlocking_conditions.EXILE_ONLY:
        team_fullfilled = no_team and localdata.exiled
    if cond_id in unlocking_conditions.NT_CLOTHING_CONDITIONS and localdata.exiled:
        team_fullfilled = False   # the normal NoTeam clothing track never returns after the exile
    if cond_id in unlocking_conditions.NOT_EXILED_ONLY:
        team_fullfilled = no_team and not localdata.exiled
    # rewards earned with the last team stay active in the squad phase (as long as their score condition holds)
    if localdata.squad_phase and cond_id in localdata.inherited_conditions:
        team_fullfilled = True
    lambda_fullfilled = lambda_func(*get_score_values_types_rawstr(req_scoretypes_str)) if req_scoretypes_str is not None else True
    if cond_id in localdata.locked_conditions:
        team_fullfilled = False     # the player has not reached this feature in the game yet (checklist)
    # "item owned" condition: every listed item must be ticked in the owned-items checklist
    for kind, key in unlocking_conditions.REQUIRED_OWNED.get(cond_id, []):
        owned = is_weapon_owned(key) if kind == "w" else is_cosmetic_owned(key // COSMETIC_KEY_FACTOR, key % COSMETIC_KEY_FACTOR)
        if not owned:
            team_fullfilled = False
    if cond_id in unlocking_conditions.WORLD_HOLD_CONDITIONS and cond_id in localdata.held_world_conds:
        lambda_fullfilled = True    # held world level: the (size-shifted, hysteresis) check was already done in update_held_world_conditions
    elif cond_id in unlocking_conditions.WORLD_HOLD_CONDITIONS:
        lambda_fullfilled = False   # the firm sizes shift the thresholds, so only update_held_world_conditions decides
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

CONFISCATION_EVIL_TOTAL = 1500   # total score from which taking weapons away counts as an evil act
CONFISCATION_TYPE_FACTOR = {weapon_types.HDG: 0.5, weapon_types.SMG: 0.8, weapon_types.ASR: 1.0, weapon_types.DMR: 1.2,
                            weapon_types.STG: 1.2, weapon_types.LMG: 1.3, weapon_types.SNR: 1.5, weapon_types.GRL: 1.5}

def confiscation_is_evil() -> bool:
    '''Beginners disarm the army (good deed, LB); advanced players (squads, rebel, high MLK/AS or high total score) just take (BR).'''
    if localdata.squad_phase or localdata.rebel_active:
        return True
    if max(get_score_value("MLK") or 0, get_score_value("AS") or 0) >= squads.HIGH_SCORE_THRESHOLD:
        return True
    total = sum((get_score_value(scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_CODE]) or 0) for i in range(scoretypes.data.__len__() // scoretypes.R_LENGTH))
    return total >= CONFISCATION_EVIL_TOTAL

def get_confiscation_points(weapon_id: int) -> int:
    '''Points for one weapon: resource price times the factor of the weapon type.'''
    wtype = weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]
    return max(1, round(_weapon_price_total(weapon_id) * CONFISCATION_TYPE_FACTOR.get(wtype, 1.0) / 100))

def credit_confiscation_points(weapon_id: int, amount: int = 1) -> tuple:
    '''Credits the points as score surplus. Returns (score code, points).'''
    code = "BR" if confiscation_is_evil() else "LB"
    points = get_confiscation_points(weapon_id) * amount
    add_score_surplus(code, points, "CONFISCATION")
    return code, points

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

def ask_counters_again() -> None:
    '''A saved person continues: the in-game counters (kills, CQC, headshots) also count what the other character did,
    so the current values are entered again as the new baseline. Call before routing to REGISTER_KILLS_PIVOT.'''
    localdata.kills_pivot_is_set = False
    localdata.headshots_pivot_is_set = False
    localdata.cqc_pivot_is_set = False
    localdata.kills_surplus = 0
    localdata.headshots_surplus = 0
    localdata.cqc_surplus = 0
    save_localdata_to_file()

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
        if wp_id in TEAMMATE_EXCLUDED_WEAPON_IDS or wp_id in teammate_rejected_weapons or not is_weapon_owned(wp_id):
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
    owned = [i for i in candidates if is_weapon_owned(i)] or candidates
    return random.choice([i for i in owned if i not in teammate_rejected_weapons] or owned)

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

def get_world_size_shifts() -> dict:
    '''Threshold scale per world track from the firm sizes: a big firm lowers the thresholds, a shrunken one raises them.
    skell track <- Skell size, rebels track <- Sentinel size, killer track <- both.'''
    def shift(i):
        ratio = get_firm_size(i) / buyers.size(i)
        return min(buyers.WORLD_SHIFT_MAX, max(buyers.WORLD_SHIFT_MIN, 1 / ratio))
    sk, se = shift(0), shift(1)
    return {"skell": sk, "rebels": se, "killer": (sk + se) / 2}

def update_held_world_conditions() -> None:
    '''
    Hysteresis for the world parameters: a level is active when its threshold is met, and stays active
    (if it already was) until the scores fall below 80% of the threshold.
    '''
    ucd = unlocking_conditions.data
    ucrlen = unlocking_conditions.R_LENGTH
    old = set(localdata.held_world_conds)
    held = []
    shifts = get_world_size_shifts()
    for cond_id in unlocking_conditions.WORLD_LEVEL_TABLE:
        shift = shifts[unlocking_conditions.WORLD_LEVEL_TABLE[cond_id][0]]
        types_str, strict = unlocking_conditions._world_condition(cond_id, shift)
        values = get_score_values_types_rawstr(types_str)
        if strict(*values) or (cond_id in old and unlocking_conditions._world_condition(cond_id, shift*unlocking_conditions.WORLD_HOLD_FACTOR)[1](*values)):
            held.append(cond_id)
    localdata.held_world_conds[:] = held

# clear unblocks array before executing, for enabling downgrading
def unblock_unlockings():
    update_held_world_conditions()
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

        # ownership checklist: the player can not use what he has not unlocked in the game yet
        if unlock_type == unlocking_types.COSMETIC and not is_cosmetic_owned(slot_id, value_id):
            continue
        if unlock_type in (unlocking_types.WEAPON_BUY_PERMISSION, unlocking_types.WEAPON_USAGE_PERMISSION) and not is_weapon_owned(slot_id):
            value_id = False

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

    # World rule: resistance and operation amber sky exclude each other (amber sky wins, it is the later stage)
    from gamedata import settings as _st, setting_states as _ss
    R0 = localdata.UNLOCKINGS_R_LENGTH
    u0 = localdata.unlockings
    def _wp_idx(slot):
        for i in range(0, u0.__len__(), R0):
            if u0[i] == unlocking_types.SETTING and u0[i+1] == slot:
                return i
        return -1
    ia = _wp_idx(_st.SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE)
    ir = _wp_idx(_st.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE)
    if ia >= 0 and ir >= 0 and u0[ia+2] == _ss.SETSTATE_ACTIVE:
        u0[ir+2] = _ss.SETSTATE_INACTIVE

    # Pending changes are NOT an event log: they are always derived from the state the player has acknowledged
    # (acked_unlockings) against the current unlockings, so no code path can swallow a change.
    R = localdata.UNLOCKINGS_R_LENGTH
    if not localdata.acked_unlockings:
        if unlockings_before.__len__() > 0:
            # old save without an acknowledged state: what was shown as unread stays unread, the rest counts as seen
            pend = {(pending_before[i], pending_before[i+1]) for i in range(0, pending_before.__len__(), R)}
            u_now = localdata.unlockings
            for i in range(0, u_now.__len__(), R):
                t, sl, v = u_now[i], u_now[i+1], u_now[i+2]
                if (t, sl) not in pend:
                    localdata.acked_unlockings.extend([t, sl, v])
        else:
            acknowledge_all_unlockings()   # very first calculation: nothing is news
    rebuild_changed_unlockings()

def acknowledge_all_unlockings() -> None:
    '''The player has seen the whole current setup: nothing is pending anymore.'''
    u = localdata.unlockings
    R = localdata.UNLOCKINGS_R_LENGTH
    localdata.acked_unlockings = []
    for i in range(0, u.__len__(), R):
        localdata.acked_unlockings.extend([u[i+localdata.UNLOCKINGS_C_TYPE], u[i+localdata.UNLOCKINGS_C_SLOT_ID], u[i+localdata.UNLOCKINGS_C_VALUE_ID]])
    localdata.changed_unlockings.clear()

def rebuild_changed_unlockings() -> None:
    '''Pending changes = every current unlocking whose (type, slot, value) differs from the acknowledged state.'''
    u = localdata.unlockings
    R = localdata.UNLOCKINGS_R_LENGTH
    acked = {}
    a = localdata.acked_unlockings
    for i in range(0, a.__len__(), 3):
        acked[(a[i], a[i+1])] = a[i+2]
    out = []
    for i in range(0, u.__len__(), R):
        t, sl, v = u[i+localdata.UNLOCKINGS_C_TYPE], u[i+localdata.UNLOCKINGS_C_SLOT_ID], u[i+localdata.UNLOCKINGS_C_VALUE_ID]
        if acked.get((t, sl), None) == v and (t, sl) in acked:
            continue
        # a buy permission that got blocked is no news (the buy notification is for newly buyable items)
        if t == unlocking_types.ITEM_BUY_PERMISSION and v == False:
            acked[(t, sl)] = v
            continue
        out.extend(u[i:i+R])
    localdata.acked_unlockings = [x for k, v in acked.items() for x in (k[0], k[1], v)]
    localdata.changed_unlockings[:] = out

def convert_sell_scorepoints_str_list(input: str, multiplier: int) -> list:
    res = []
    split_input = input.split(",")
    for splits in split_input:
        last_split = splits.split(":")
        score_code = last_split[0]
        value = int(last_split[1])*multiplier
        res.append((score_code, value))
    return res

def add_sell_values_to_score_surpluses() -> list:
    '''Pays the market cart, every row at the buyer it was added with (-1 = best price). Returns [(item id, amount, buyer, moral code, moral value)].'''
    d = localdata.market_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    out = []
    for i in range(d.__len__() // drlen):
        read_item_id = d[i*drlen+localdata.SELLING_CART_ITEM_ID]
        read_item_amount = d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT]
        b, vals, mcode, mval = get_item_sell_offer(read_item_id, read_item_amount, d[i*drlen+localdata.SELLING_CART_BUYER])
        _, parts = get_item_code_factors(read_item_id, read_item_amount, b)
        cat = get_item_category(read_item_id)
        for (score_code, value), (code, base_v, _) in zip(vals, parts):
            # saturation, rival growth and the penalty work per product category of every score code
            code_cat = code if code == cat or get_demand_factor(b, code) > 0 else cat
            book_market_sale(b, code_cat, base_v)
            apply_competitor_penalty(b, code_cat)
            grow_by_delivery(b, code_cat, value)
            add_score_surplus(score_code, value, f"SOLD ITEMS ({buyers.name(b)})")
        add_score_surplus(mcode, mval, f"MORAL BONUS ({buyers.name(b)})")
        out.append((read_item_id, read_item_amount, b, mcode, mval))
    return out


# ---- stock market ----
def get_item_category(item_id: int) -> str:
    return items.data[item_id*items.R_LENGTH+items.C_SELL_SCOREPOINTS].split(",")[0].split(":")[0]

def get_weapon_category(weapon_id: int) -> str:
    return "W%d" % weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]

def get_demand_factor(buyer_i: int, category: str, round_no: int = None) -> float:
    '''Price factor of a buyer for a category in the current round: fixed part times a damped random wobble of +-15%.'''
    if category not in get_firm_interests(buyer_i, round_no):
        return 0.0
    rng = random.Random(f"{localdata.round_number if round_no is None else round_no}-{buyer_i}-{category}")
    f = buyers.category_factor(buyer_i, category) * (0.85 + rng.random() * 0.30) * get_growth_pressure(buyer_i, round_no)
    f *= get_competition_factor(buyer_i, category, round_no)
    if buyer_i >= 2 and buyers.is_good(buyer_i) and str(buyer_i) not in localdata.firms_taken:
        growth = max(0.0, get_firm_size(buyer_i, round_no) / buyers.size(buyer_i) - 1)
        if str(buyer_i) in localdata.firm_exclusive:
            f *= buyers.EXCLUSIVE_PRICE_FACTOR
        f *= 1 - buyers.GIANT_PRICE_PRESSURE * min(1.0, growth / (buyers.GIANT_PRESSURE_RATIO - 1))   # the big ones undercut growing good firms
    if localdata.firm_penalty.get(str(buyer_i), 0) > 0:
        f *= buyers.PENALTY_DEMAND   # hidden consequence of a betrayed firm
    return f

def get_firm_interests(buyer_i: int, round_no: int = None) -> list:
    '''Product categories a firm demands. Young firms only need their core products, more interests develop with growth.'''
    return buyers.interests(buyer_i, get_firm_size(buyer_i, round_no) / buyers.size(buyer_i))

def get_rivals(buyer_i: int, category: str, round_no: int = None) -> list:
    '''Other founded firms (>= 2) with the same product interest.'''
    return [b for b in get_active_buyers() if b >= 2 and b != buyer_i and category in get_firm_interests(b, round_no)]

def get_competition_factor(buyer_i: int, category: str, round_no: int = None) -> float:
    '''Firms with the same product interest push each other's prices down. The bigger firm displaces the smaller one more strongly.'''
    if buyer_i < 2:
        return 1.0
    own = get_firm_size(buyer_i, round_no)
    loss = 0.0
    for b in get_rivals(buyer_i, category, round_no):
        other = get_firm_size(b, round_no)
        loss += buyers.COMPETITION_PRICE * 2 * other / (own + other)
    return max(0.5, 1 - loss)

def get_growth_pressure(buyer_i: int, round_no: int = None) -> float:
    '''Young firms (>= 2) have an enormous growth pressure and so a large demand, until they stand on their own feet.'''
    if buyer_i < 2:
        return 1.0
    progress = (get_firm_size(buyer_i, round_no) / buyers.size(buyer_i) - 1) / (buyers.AUTONOMY_FACTOR - 1)
    return 1 + buyers.PRESSURE_DEMAND * max(0.0, 1 - progress)

def firm_exists(buyer_i: int) -> bool:
    '''Skell and Sentinel always exist. The other firms are founded one after another and deleted at raid start.'''
    if buyer_i < 2:
        return True
    if buyer_i >= buyers.NEWGEN_FIRST:
        return str(buyer_i) in localdata.firms_founded and str(buyer_i) not in localdata.firms_raided
    if localdata.firms_dissolved or str(buyer_i) in localdata.firms_raided:
        return False
    if buyer_i in buyers.FOUNDING_ROUND:
        return localdata.round_number >= buyers.FOUNDING_ROUND[buyer_i]
    return str(buyer_i) in localdata.firms_founded

def is_good_firm(buyer_i: int) -> bool:
    '''Good by nature, unless Skell bought the firm.'''
    return buyers.is_good(buyer_i) and str(buyer_i) not in localdata.firms_taken

def get_active_buyers() -> list:
    return [b for b in range(buyers.count()) if firm_exists(b)]

def get_shares(buyer_i: int) -> int:
    return int(localdata.shares.get(str(buyer_i), 0))

def get_own_firm() -> int:
    '''Firm that employs the player (-1 = none or not existing).'''
    if localdata.current_team_id != teams.NO_TEAM:
        own = buyers.job_firm_of(localdata.current_team_id)
        if own >= 0 and firm_exists(own):
            return own
    return -1

def is_manager() -> bool:
    '''The player counts as manager of the employing firm only with more than MANAGER_SHARE % of its shares.'''
    own = get_own_firm()
    return own >= 0 and get_shares(own) > buyers.MANAGER_SHARE

SPY_INTEL_TYPE = {5: "AS", 6: "MLK", 7: "CV"}   # intel score per job firm
SPY_INTEL_PER_REPORT = 20

def is_spy_job() -> bool:
    '''The employing firm was bought by Skell: the job is an infiltration (intel instead of goods).'''
    own = get_own_firm()
    return own >= 0 and str(own) in localdata.firms_taken

def spy_intel_tick() -> None:
    '''Every report of a spy job delivers intel (score) instead of goods for the firm.'''
    if is_spy_job():
        add_score_surplus(SPY_INTEL_TYPE.get(get_own_firm(), "MLK"), SPY_INTEL_PER_REPORT, "INTEL (SPY JOB)")

def get_sellable_buyers(category: str = None) -> list:
    '''Firms that demand the category. The employed player delivers what his firm needs to his firm only,
    unless he owns more than MANAGER_SHARE % of its shares. A spy (firm bought by Skell) sells to nobody forced and not to his target.'''
    active = get_active_buyers()
    if is_spy_job():
        own = get_own_firm()
        rest = [b for b in active if b != own]
        if category is not None:
            rest = [b for b in rest if get_demand_factor(b, category) > 0] or rest
        return rest or active
    if category is not None:
        active = [b for b in active if get_demand_factor(b, category) > 0] or active
    own = get_own_firm()
    if own >= 0 and own in active and category is not None and not is_manager():
        return [own]
    return active

def apply_competitor_penalty(buyer_i: int, category: str) -> None:
    '''A manager sells to a competitor what his own firm needs: the own firm shrinks and its demand drops for a while (never announced).'''
    own = get_own_firm()
    if own < 0 or buyer_i == own or not is_manager() or category not in get_firm_interests(own):
        return
    grow_buyer(own, -buyers.PENALTY_SHRINK * get_firm_size(own) * 1000 / (buyers.size(own) * buyers.growth_rate(own)))
    localdata.firm_penalty[str(own)] = buyers.PENALTY_REPORTS

def grow_by_delivery(buyer_i: int, category: str, paid_value: float) -> None:
    '''Growth from a delivery is split between the firms with the same product interest, by size.'''
    group = [buyer_i] + (get_rivals(buyer_i, category) if buyer_i >= 2 else [])
    total = sum(get_firm_size(b) for b in group)
    for b in group:
        g = paid_value * get_firm_size(b) / total
        if b >= 2 and localdata.round_number < localdata.firm_embargo.get(str(b), 0):
            g *= buyers.EMBARGO_GROWTH_FACTOR   # transport blocked
        if b >= 2 and str(b) in localdata.firm_exclusive:
            grow_buyer(0, g * buyers.EXCLUSIVE_SKELL_SHARE)   # forced contract: part of the growth goes to Skell
            g *= 1 - buyers.EXCLUSIVE_SKELL_SHARE
        grow_buyer(b, g)
        if paid_value > 0:
            localdata.firm_supplied[str(b)] = localdata.round_number

# ---- shares ----
def split_by_share_scores(buyer_i: int, total: float, up: bool = True) -> dict:
    '''Splits a value in score points over the scores a share of the firm costs (weighted by the firm's need).'''
    w = buyers.share_scores(buyer_i)
    s = sum(w.values())
    f = math.ceil if up else math.floor
    return {k: max(1 if up else 0, int(f(total * v / s))) for k, v in w.items()}

def split_yield(buyer_i: int, total: float) -> dict:
    '''Yield split over the scores the firm yields in at its current size (more score types when bigger).'''
    w = buyers.yield_scores(buyer_i, get_firm_size(buyer_i))
    s = sum(w.values())
    return {k: int(math.floor(total * v / s)) for k, v in w.items()}

def get_other_shares(buyer_i: int) -> int:
    '''Percent of the firm held by the other character (the stashed one).'''
    return int((localdata.rebel_stash or {}).get("shares", {}).get(str(buyer_i), 0))

def get_max_shares(buyer_i: int) -> int:
    '''Skell and Sentinel are only buyable as a minority holding. Both characters together never own more than 100 %.'''
    cap = buyers.GIANT_MAX_SHARE if buyer_i < 2 else 100
    return max(0, min(cap, 100 - get_other_shares(buyer_i)))

def get_share_price(buyer_i: int, owned: int = None) -> dict:
    '''Buy price of the next 1 % of a firm: score -> points. The more you already own, the dearer (control package).'''
    o = get_shares(buyer_i) if owned is None else owned
    stair = 1 + buyers.SHARE_STAIR * (o / 100) ** 2
    return split_by_share_scores(buyer_i, get_stock_price(buyer_i) / 100 * stair)

def get_share_price_total(buyer_i: int, percent: int) -> dict:
    '''Price of buying `percent` more percent, every single percent at its own stair price.'''
    o = get_shares(buyer_i)
    total = {}
    for i in range(percent):
        for k, v in get_share_price(buyer_i, o + i).items():
            total[k] = total.get(k, 0) + v
    return total

def get_share_sell_price(buyer_i: int) -> dict:
    return split_by_share_scores(buyer_i, get_stock_price(buyer_i) / 100 * (1 - buyers.SHARE_SPREAD), False)

def price_to_raw(price: dict, percent: int = 1) -> str:
    return ",".join(f"{k}:{v * percent}" for k, v in price.items())

def price_to_str(price: dict) -> str:
    return ", ".join(f"{k}:{v}" for k, v in price.items())

def buy_shares(buyer_i: int, percent: int) -> bool:
    percent = min(percent, get_max_shares(buyer_i) - get_shares(buyer_i))
    if percent <= 0 or not firm_exists(buyer_i):
        return False
    raw = price_to_raw(get_share_price_total(buyer_i, percent))
    if not check_score_values_price_buyable_rawstr(raw):
        return False
    subtract_from_scores_rawstr(raw)
    localdata.shares[str(buyer_i)] = get_shares(buyer_i) + percent
    grow_share_pressure(buyer_i, percent)
    return True

def grow_share_pressure(buyer_i: int, percent: int) -> None:
    '''Trading shares moves the firm value: selling drains the size, buying lifts it (percent < 0 = sold).'''
    grow_buyer(buyer_i, percent / 100 * buyers.SHARE_PRESSURE * get_firm_size(buyer_i) * 1000 / (buyers.size(buyer_i) * buyers.growth_rate(buyer_i)))

def sell_shares(buyer_i: int, percent: int) -> bool:
    percent = min(percent, get_shares(buyer_i))
    if percent <= 0:
        return False
    for k, v in get_share_sell_price(buyer_i).items():
        add_score_surplus(k, v * percent, f"SHARES SOLD ({buyers.name(buyer_i)})")
    localdata.shares[str(buyer_i)] = get_shares(buyer_i) - percent
    grow_share_pressure(buyer_i, -percent)
    return True

def get_autonomous_yield(buyer_i: int) -> float:
    '''Yield per report: the player's share of what the firm produced on its own (the part he does not already drive himself).'''
    if buyer_i < 2:
        return 0
    own = get_shares(buyer_i) / 100
    return own * (1 - own) * buyers.AUTONOMOUS_GROWTH * get_stock_price(buyer_i)

def get_dividend(b: int) -> dict:
    '''Dividend per report of the held shares: score -> points. The giants pay in BR.'''
    d = get_stock_price(b) * get_shares(b) / 100 * buyers.DIVIDEND_RATE
    if b < 2:
        d *= buyers.GIANT_DIVIDEND_FACTOR
        return {"BR": int(d)} if d >= 1 else {}
    return {k: v for k, v in split_by_share_scores(b, d, False).items() if v > 0}

def get_payout(b: int) -> dict:
    '''Everything a firm pays per report: dividend + the player's part of the firm's own growth (score -> points).'''
    out = dict(get_dividend(b))
    for k, amount in split_yield(b, get_autonomous_yield(b)).items():
        if amount > 0:
            out[k] = out.get(k, 0) + amount
    return out

def pay_dividends() -> None:
    '''Called at each report: every firm pays its payout (dividend + own-growth yield) in the scores of the firm.'''
    for b in get_active_buyers():
        for k, amount in get_payout(b).items():
            add_score_surplus(k, amount, f"PAYOUT ({buyers.name(b)})")

HELP_EVENT_TOPICS = {"raid": "raid", "buyout": "raid", "absorbed": "raid", "offer": "raid", "bankrupt": "bankrupt",
                     "embargo": "giants", "exclusive": "giants", "exclusive_voluntary": "giants"}

def unlock_help(topic: str) -> None:
    '''A stocks help entry appears once the matching event was seen for the first time.'''
    if topic not in localdata.help_unlocked:
        localdata.help_unlocked.append(topic)

def unlock_help_for_events(events: list) -> None:
    for b, kind in events:
        if kind in HELP_EVENT_TOPICS:
            unlock_help(HELP_EVENT_TOPICS[kind])

def found_new_firms() -> list:
    '''Called at each report: firms 2-4 that exist now but were not seen yet. The founding player gets FOUNDER_SHARE % of each.'''
    new = []
    if localdata.rebel_active:
        return new   # the rebel founded nothing and gets no gift shares: the firms were there before him
    for b in buyers.FOUNDING_ROUND:
        if firm_exists(b) and str(b) not in localdata.shares:
            localdata.shares[str(b)] = buyers.FOUNDER_SHARE
            new.append(b)
    return new

def skell_takeover_roll() -> list:
    '''Called at each report: Skell may take over good firms that compete with it. Returns [(firm, "raid"|"buyout"|"absorbed")]. Bought firms are drained at every report until absorbed.
    Raid: the firm is gone with the shares of the player. Buyout: the firm turns evil, the player keeps the shares.'''
    events = []
    for b in get_active_buyers():
        if b >= 2 and str(b) in localdata.firms_taken:
            # vampire: Skell sucks the bought firm dry, the value moves to Skell
            size = get_firm_size(b)
            value = size * buyers.DRAIN_RATE
            grow_buyer(b, -value * 1000 / (buyers.size(b) * buyers.growth_rate(b)))
            grow_buyer(0, value * 1000 / (buyers.size(0) * buyers.growth_rate(0)))
            if size - value < buyers.size(b) * buyers.ABSORB_RATIO:
                localdata.firms_raided[str(b)] = localdata.round_number
                localdata.shares.pop(str(b), None)
                localdata.firm_penalty.pop(str(b), None)
                events.append((b, "absorbed"))
    for b in get_active_buyers():
        if b < 2 or str(b) in localdata.firms_taken:
            continue
        if not buyers.is_good(b):
            # evil competitor: Skell buys it quietly (no raid), the player can then spy in it
            if random.random() < buyers.takeover_chance(b, get_firm_size(b)):
                localdata.firms_taken[str(b)] = localdata.round_number
                events.append((b, "buyout"))
            continue
        size = get_firm_size(b)
        declined = str(b) in localdata.firms_declined
        chance = buyers.takeover_chance(b, size)
        if is_substitute_supplier(b):
            chance = chance * buyers.SUPPLY_CUT_FACTOR if buyers.is_offshore(b) else max(chance * buyers.SUPPLY_CUT_FACTOR, buyers.SUPPLY_CUT_CHANCE)
        if declined:
            chance = max(chance, buyers.DECLINED_RAID_CHANCE)
        if random.random() >= chance:
            continue
        if declined or buyers.is_military_or_tech(b) or random.random() < buyers.raid_share(size):
            localdata.firms_raided[str(b)] = localdata.round_number
            localdata.shares.pop(str(b), None)
            localdata.firm_penalty.pop(str(b), None)
            localdata.firms_declined.pop(str(b), None)
            events.append((b, "raid"))
        elif get_shares(b) > 0:
            events.append((b, "offer"))   # the player decides: accept_skell_offer / decline_skell_offer
        else:
            localdata.firms_taken[str(b)] = localdata.round_number
            events.append((b, "buyout"))
    return events

def giants_counter_roll() -> list:
    '''Called at each report: the giants weigh how to deal with a good firm that supplies another good firm (substitute supplier) and pick at most one move:
    quiet buyout (Skell, cheap for small firms), embargo (Sentinel, temporary, cheap) or exclusive contract (Skell, for big firms that are too expensive to buy; the firm stays good but stops supplying others).
    Returns [(b, "buyout"|"offer"|"embargo"|"exclusive")].'''
    if random.random() >= buyers.GIANT_ACT_CHANCE:
        return []
    cur = localdata.round_number
    skell = max(1.0, get_firm_size(0))
    best = (0.0, None, None)
    for b in get_active_buyers():
        if b < 2 or not firm_can_fail(b) or str(b) in localdata.firm_exclusive or not is_substitute_supplier(b):
            continue
        r = get_firm_size(b) / skell
        options = {"exclusive": 0.2 + 0.8 * min(1.0, r * 2.5)}
        if str(b) not in localdata.firms_declined:
            options["buyout"] = 0.85 - min(0.85, r * 2)
        if cur >= localdata.firm_embargo.get(str(b), 0):
            options["embargo"] = 0.55 + (0.25 if is_firm_in_crisis(b) else 0.0)
        for kind, score in options.items():
            score *= random.uniform(0.8, 1.2)
            if score > best[0]:
                best = (score, b, kind)
    score, b, kind = best
    if b is None or score < buyers.GIANT_ACT_THRESHOLD:
        return []
    if kind == "embargo":
        localdata.firm_embargo[str(b)] = cur + random.randint(*buyers.EMBARGO_LENGTH)
    elif kind == "exclusive":
        voluntary = is_firm_in_crisis(b) or random.random() < 0.35   # a firm in trouble seeks Skell's protection, otherwise it is forced
        localdata.firm_exclusive[str(b)] = "voluntary" if voluntary else "forced"
        if voluntary:
            kind = "exclusive_voluntary"
            localdata.firm_crisis.pop(str(b), None)
    elif get_shares(b) > 0:
        kind = "offer"   # the player decides: accept_skell_offer / decline_skell_offer
    else:
        localdata.firms_taken[str(b)] = cur
    return [(b, kind)]

def get_skell_offer_value(b: int) -> dict:
    '''What Skell pays for all shares of the player in firm b: full share value plus a surcharge (no spread).'''
    value = get_stock_price(b) / 100 * get_shares(b) * (1 + buyers.OFFER_SURCHARGE)
    return split_by_share_scores(b, value, False)

def accept_skell_offer(b: int) -> None:
    '''The player sells: pays out, BR for helping Skell, the firm turns evil (drained from then on).'''
    value = get_stock_price(b) / 100 * get_shares(b)
    for k, v in get_skell_offer_value(b).items():
        add_score_surplus(k, v, f"SKELL OFFER ({buyers.name(b)})")
    add_score_surplus("BR", value * buyers.MORAL_SURCHARGE, f"MORAL BONUS ({buyers.name(b)})")
    localdata.shares.pop(str(b), None)
    localdata.firm_penalty.pop(str(b), None)
    localdata.firms_taken[str(b)] = localdata.round_number

def decline_skell_offer(b: int) -> None:
    '''The player refuses: the firm stays good but Skell will raid it with a raised chance.'''
    localdata.firms_declined[str(b)] = localdata.round_number

def get_founding_worth(keys: list) -> dict:
    '''A founder weighs up every product: how strong the demand is now (best current price factor, incl. saturation)
    against how many firms already serve it. Unserved products count as an open gap of average demand.'''
    active = get_active_buyers()
    worth = {}
    for k in keys:
        prices = [f for f in (get_price_factor(b, k) for b in active) if f > 0]
        worth[k] = (max(prices) if prices else 1.0) / (1 + len(prices))
    return worth

def spawn_newgen_firms() -> list:
    '''Called at each report: after the raid aftermath has cooled down, new firms appear one by one. Returns the IDs of the firms founded now.'''
    if localdata.newgen_start < 0 or localdata.round_number < localdata.newgen_start:
        return []
    new = []
    off = spawn_offshore_firm()
    if off is not None:
        new.append(off)
    keys = ["W%d" % t for t in (weapon_types.SMG, weapon_types.SNR, weapon_types.DMR, weapon_types.ASR, weapon_types.LMG, weapon_types.STG, weapon_types.GRL, weapon_types.HDG)] + ["TCH"] + buyers.NEWGEN_EXTRA_KEYS   # full spectrum
    worth = get_founding_worth(keys)
    pool = list(keys)
    picked = []
    for _ in range(random.randint(3, 4)):
        picked.append(pool.pop(random.choices(range(len(pool)), weights=[worth[k] for k in pool])[0]))
    cats = {k: round(random.uniform(1.05, 1.3), 2) for k in picked}
    # the founding only happens if it pays off: the chance falls with a weak worth of the chosen products
    profit = sum(worth[k] for k in picked) / len(picked)
    if random.random() >= buyers.NEWGEN_SPAWN_CHANCE * min(1.0, profit / buyers.NEWGEN_PROFIT_MIN):
        return new
    used = {buyers.name(b) for b in range(buyers.count())}
    for _ in range(50):
        nm = f"{random.choice(buyers.NEWGEN_NAMES[0])} {random.choice(buyers.NEWGEN_NAMES[1])}"
        if nm not in used:
            break
    localdata.newgen_firms.append([nm, buyers.NEWGEN_TEXT if sum(buyers.is_military_cat(k) for k in cats) * 2 > len(cats) else buyers.NEWGEN_TEXT_MIXED, cats, random.randrange(150, 251, 10)])
    buyers.rebuild(localdata.newgen_firms)
    localdata.firms_founded[str(buyers.NEWGEN_FIRST + len(localdata.newgen_firms) - 1)] = localdata.round_number
    new.append(buyers.NEWGEN_FIRST + len(localdata.newgen_firms) - 1)
    return new

def spawn_offshore_firm(force: bool = False):
    '''Good firms overseas appear after the raid aftermath too (silently); Skell's reach does not extend to them.
    force = replacement for a bankrupt firm (no chance roll). Returns the ID of the new firm or None.'''
    # no hard cap: the founder picks the product set that pays off best (demand against firms already serving it)
    worth = get_founding_worth(sorted({k for c in buyers.OFFSHORE_CATS for k in c}))
    mean = [sum(worth[k] for k in c) / len(c) for c in buyers.OFFSHORE_CATS]
    i = random.choices(range(len(mean)), weights=mean)[0]
    if not force and random.random() >= buyers.OFFSHORE_SPAWN_CHANCE * min(1.0, mean[i] / buyers.NEWGEN_PROFIT_MIN):
        return None
    used = {buyers.name(b) for b in range(buyers.count())}
    names = [n for n in buyers.OFFSHORE_NAMES if n not in used]
    if not names:
        base = random.choice(buyers.OFFSHORE_NAMES)
        n = 2
        while f"{base} {n}" in used:
            n += 1
        names = [f"{base} {n}"]
    unlock_help("offshore")
    localdata.newgen_firms.append([random.choice(names), buyers.OFFSHORE_TEXT, {k: round(v + random.uniform(-buyers.OFFSHORE_JITTER, buyers.OFFSHORE_JITTER), 2) for k, v in buyers.OFFSHORE_CATS[i].items()}, random.randrange(150, 251, 10), True])
    buyers.rebuild(localdata.newgen_firms)
    localdata.firms_founded[str(buyers.NEWGEN_FIRST + len(localdata.newgen_firms) - 1)] = localdata.round_number
    return buyers.NEWGEN_FIRST + len(localdata.newgen_firms) - 1

def firm_can_fail(b: int) -> bool:
    '''Good firms on their own (not bought by Skell) can run into crisis and go bankrupt.'''
    return b >= 2 and firm_exists(b) and buyers.is_good(b) and str(b) not in localdata.firms_taken

def is_firm_in_crisis(b: int) -> bool:
    return firm_can_fail(b) and get_firm_size(b) < buyers.CRISIS_WARN_RATIO * buyers.size(b)

def has_substitute_supplier(b: int) -> bool:
    '''A healthy good firm with an overlapping product interest can supply the firm instead of the player.'''
    cur = localdata.round_number
    mine = set(get_firm_interests(b))
    for o in range(2, buyers.count()):
        if o != b and firm_can_fail(o) and str(o) not in localdata.firm_exclusive and cur >= localdata.firm_crisis.get(str(o), 0) and not is_firm_in_crisis(o) \
                and mine & set(get_firm_interests(o)):
            return True
    return False

def is_substitute_supplier(b: int) -> bool:
    '''Firm b currently supplies another good firm that gets no deliveries from the player (a target for Skell).'''
    cur = localdata.round_number
    if str(b) in localdata.firm_exclusive:
        return False
    mine = set(get_firm_interests(b))
    for o in range(2, buyers.count()):
        if o == b or not firm_can_fail(o):
            continue
        last = max(localdata.firm_supplied.get(str(o), 0), int(localdata.firms_founded.get(str(o), 0)))
        if cur - last >= buyers.SUPPLY_REPORTS + buyers.SUBSTITUTE_DELAY and mine & set(get_firm_interests(o)):
            return True
    return False

def firm_crisis_roll() -> list:
    '''Called at each report: good firms may run into a crisis (random) or starve (no demand for a long time) and go bankrupt.
    Bankrupt firms vanish with worthless shares, a new good firm replaces them after a few reports. Returns [(b, "bankrupt")].'''
    events = []
    cur = localdata.round_number
    for b in range(2, buyers.count()):
        if not firm_can_fail(b):
            continue
        k = str(b)
        last = max(localdata.firm_supplied.get(k, 0), int(localdata.firms_founded.get(k, 0)))
        gap = cur - last
        unsupplied = gap >= buyers.SUPPLY_REPORTS and not (gap >= buyers.SUPPLY_REPORTS + buyers.SUBSTITUTE_DELAY and has_substitute_supplier(b))
        if localdata.firm_exclusive.get(k) == "voluntary":
            continue   # protected by Skell (price: discount and share of growth)
        chance = buyers.CRISIS_CHANCE_UNSUPPLIED if unsupplied else buyers.CRISIS_CHANCE   # no delivery: buys elsewhere, dearer, until a substitute supplier is found
        if cur < localdata.firm_embargo.get(k, 0):
            chance = min(0.95, chance * buyers.EMBARGO_CRISIS_FACTOR)
        if cur >= localdata.firm_crisis.get(k, 0) and random.random() < chance:
            localdata.firm_crisis[k] = cur + random.randint(*buyers.CRISIS_LENGTH)   # independent of the player
        if cur < localdata.firm_crisis.get(k, 0):
            grow_buyer(b, -buyers.CRISIS_SHRINK * get_firm_size(b) * 1000 / (buyers.size(b) * buyers.growth_rate(b)))
        if get_firm_size(b) < buyers.BANKRUPT_RATIO * buyers.size(b):
            localdata.firms_raided[k] = cur
            for d in (localdata.shares, localdata.firm_penalty, localdata.firms_declined, localdata.firm_crisis, localdata.firm_supplied, localdata.firm_embargo, localdata.firm_exclusive):
                d.pop(k, None)
            localdata.firms_replace.append(cur + random.randint(*buyers.REPLACE_DELAY))
            events.append((b, "bankrupt"))
    return events

def found_replacement_firms() -> list:
    '''Called at each report: founds the good firms that replace bankrupt ones.'''
    due = [r for r in localdata.firms_replace if r <= localdata.round_number]
    if not due:
        return []
    localdata.firms_replace = [r for r in localdata.firms_replace if r > localdata.round_number]
    return [spawn_offshore_firm(True) for _ in due]

def get_player_firms() -> list:
    return [b for b in get_active_buyers() if b >= 2 and get_shares(b) > 0]

def redistribute_shares() -> None:
    '''Death: the next person owns shares of some small firms or none at all (random).'''
    rnd = random.Random()
    localdata.shares.clear()
    for b in buyers.FOUNDING_ROUND:
        if firm_exists(b):
            localdata.shares[str(b)] = 0
    if rnd.random() < buyers.NO_SHARES_CHANCE:
        return
    for b in buyers.FOUNDING_ROUND:
        if firm_exists(b) and rnd.random() < buyers.OWNER_CHANCE:
            localdata.shares[str(b)] = rnd.randrange(5, buyers.FOUNDER_SHARE + 1, 5)

def get_best_factor_history(category: str, rounds: int = 12, buyer_i: int = -1) -> list:
    '''Price factor of a category in the last rounds (oldest first), for the market chart: of the given buyer,
    or the best offer of all buyers (buyer_i -1).'''
    cur = localdata.round_number
    rs = range(max(0, cur-rounds+1), cur+1)
    sellable = get_sellable_buyers(category)
    def at(b: int, r: int) -> float:
        # the current point includes the saturation (like the price table), the past ones only the demand (saturation is not stored)
        return get_price_factor(b, category) if r == cur else get_demand_factor(b, category, r)
    if buyer_i in sellable:
        return [at(buyer_i, r) if _firm_existed_at(buyer_i, r) else None for r in rs]
    return [max((at(b, r) for b in sellable if _firm_existed_at(b, r)), default=None) for r in rs]

def _firm_existed_at(buyer_i: int, round_no: int) -> bool:
    '''Did the firm already exist in that report? (for the price history: no prices before the founding)'''
    if buyer_i < 2:
        return True
    if buyer_i in buyers.FOUNDING_ROUND and str(buyer_i) not in localdata.firms_founded:
        return round_no >= buyers.FOUNDING_ROUND[buyer_i]
    return round_no >= localdata.firms_founded.get(str(buyer_i), 0)

def get_saturation_factor(buyer_i: int, category: str, base_value: float = 0) -> float:
    '''Price factor (<= 1) from what was sold lately to this buyer in this category. The bigger the buyer, the less a sale matters.
    base_value = value of the sale itself (its middle counts, so a big sale is cheaper on average).'''
    sold = localdata.market_saturation.get(f"{buyer_i},{category}", 0)
    return 1 / (1 + (sold + base_value / 2) / get_firm_size(buyer_i))

def get_buyer_growth(buyer_i: int, round_no: int = None) -> float:
    '''Accumulated paid value delivered to the firm: live value now, the snapshot of that report in the past.'''
    cur = localdata.round_number
    if round_no is None or round_no >= cur:
        return localdata.buyer_growth.get(str(buyer_i), 0)
    hist = localdata.buyer_growth_hist.get(str(buyer_i), [])
    idx = len(hist) - 1 - (cur - round_no)
    return hist[idx] if 0 <= idx < len(hist) else 0

def get_firm_size(buyer_i: int, round_no: int = None) -> float:
    '''Firm size: base size, grown by long supply of what the firm demands.'''
    base = buyers.size(buyer_i)
    ratio = 1 + buyers.growth_rate(buyer_i) * get_buyer_growth(buyer_i, round_no) / 1000
    if buyer_i < 2:
        ratio = max(buyers.GIANT_MIN_RATIO, ratio)   # Skell and Sentinel swing around their start size, but only down to GIANT_MIN_RATIO
    if ratio > 1:   # saturation: fast growth at first, then it flattens towards SIZE_SATURATION x the start size
        room = buyers.SIZE_SATURATION - 1
        ratio = 1 + room * (1 - math.exp(-(ratio - 1) / room))
    size = base * ratio
    return size

def get_stock_price(buyer_i: int, round_no: int = None) -> float:
    '''Stock price = firm size with a market wobble of +-STOCK_WOBBLE per report.'''
    r = localdata.round_number if round_no is None else round_no
    wobble = (random.Random(f"stock-{r}-{buyer_i}").random() * 2 - 1) * buyers.STOCK_WOBBLE
    return get_firm_size(buyer_i, r) * buyers.STOCK_PRICE_SCALE * (1 + wobble)

def firm_founded_round(buyer_i: int) -> int:
    '''Report number from which the firm exists (0 for Skell / Sentinel).'''
    if buyer_i in buyers.FOUNDING_ROUND:
        return buyers.FOUNDING_ROUND[buyer_i]
    return int(localdata.firms_founded.get(str(buyer_i), 0))

def get_stock_history(buyer_i: int, rounds: int = 12) -> list:
    '''Price history, only from the founding of the firm on (a firm has no chart before it exists).'''
    cur = localdata.round_number
    start = max(0, cur-rounds+1, firm_founded_round(buyer_i))
    return [get_stock_price(buyer_i, r) for r in range(min(start, cur), cur+1)]

def grow_buyer(buyer_i: int, paid_value: float) -> None:
    k = str(buyer_i)
    localdata.buyer_growth[k] = localdata.buyer_growth.get(k, 0) + paid_value

def get_player_activity(buyer_i: int) -> float:
    '''0..1: how much the player's own activity feeds a giant. Skell <- BR, Sentinel <- the stronger of MLK and AS.'''
    sv = lambda t: max(0.0, get_score_value(t) or 0)
    if buyer_i == 0:
        return min(1.0, sv("BR") / buyers.ACTIVITY_REF_BR)
    return min(1.0, max(sv("MLK") / buyers.ACTIVITY_REF_MLK, sv("AS") / buyers.ACTIVITY_REF_AS))

def snapshot_buyer_growth() -> None:
    '''Called at each report: remembers the growth of every firm for the stock chart.'''
    for k in list(localdata.firm_penalty):
        localdata.firm_penalty[k] -= 1
        if localdata.firm_penalty[k] <= 0:
            del localdata.firm_penalty[k]
    for b in get_active_buyers():
        if get_shares(b) < 100:
            # autonomy: the less of the firm the player owns, the more it grows on its own (Skell/Sentinel too)
            grow_buyer(b, (1 - get_shares(b) / 100) * buyers.AUTONOMOUS_GROWTH * get_firm_size(b) * 1000 / (buyers.size(b) * buyers.growth_rate(b)))
        if b < 2:
            size = get_firm_size(b)
            wobble = (random.Random(f"giant-{localdata.round_number}-{b}").random() * 2 - 1) * buyers.GIANT_WOBBLE
            # a random swing and a pull back towards the start size (the firms shape the world, not the other way round)
            # player activity (BR for Skell, MLK/AS for Sentinel) feeds the giants' business; the firm sizes then shift the world thresholds
            delta = size * (get_player_activity(b) * buyers.ACTIVITY_GROWTH + wobble)
            grow_buyer(b, delta * 1000 / (buyers.size(b) * buyers.growth_rate(b)) - buyers.WORLD_DECAY * max(0.0, localdata.buyer_growth.get(str(b), 0)))
            low = (buyers.GIANT_MIN_RATIO - 1) * 1000 / buyers.growth_rate(b)
            if localdata.buyer_growth.get(str(b), 0) < low:
                localdata.buyer_growth[str(b)] = low   # they can shrink below the start size, but not past the floor
        h = localdata.buyer_growth_hist.setdefault(str(b), [])
        h.append(localdata.buyer_growth.get(str(b), 0))
        del h[:-60]

def book_market_sale(buyer_i: int, category: str, base_value: float) -> None:
    k = f"{buyer_i},{category}"
    localdata.market_saturation[k] = localdata.market_saturation.get(k, 0) + base_value

def recover_market_saturation() -> None:
    '''After each report the buyers recover a part of their demand.'''
    for k in list(localdata.market_saturation):
        v = localdata.market_saturation[k] * buyers.SATURATION_RECOVERY
        if v < 1:
            del localdata.market_saturation[k]
        else:
            localdata.market_saturation[k] = v

def get_price_factor(buyer_i: int, category: str, base_value: float = 0) -> float:
    return get_demand_factor(buyer_i, category) * get_saturation_factor(buyer_i, category, base_value)

def get_best_buyer(category: str, base_value: float = 0) -> tuple:
    best = max(get_sellable_buyers(category), key=lambda b: (get_price_factor(b, category, base_value), -b))
    return best, get_price_factor(best, category, base_value)

def resolve_buyer(category: str, buyer_i: int, base_value: float = 0) -> tuple:
    '''buyer_i -1 = best price. Returns (buyer index, factor incl. saturation).'''
    if buyer_i not in get_sellable_buyers(category):
        return get_best_buyer(category, base_value)
    return buyer_i, get_price_factor(buyer_i, category, base_value)

def _moral_surcharge(buyer_i: int, total_value: int) -> tuple:
    code = "LB" if is_good_firm(buyer_i) else "BR"
    return code, int(round(total_value * buyers.MORAL_SURCHARGE))

def _code_factor(b: int, code: str, primary: str, base_value: float) -> float:
    '''Price factor of buyer b for one score code of an item. A code the buyer has no demand for is paid like the main category.'''
    f = get_price_factor(b, code, base_value) if code != primary and get_demand_factor(b, code) > 0 else None
    return f if f is not None else get_price_factor(b, primary, base_value)

def get_item_code_factors(item_id: int, amount: int, buyer_i: int) -> tuple:
    '''(buyer index, [(code, base value, factor)]): every score code of the item has its own demand factor at the buyer.
    The buyer is chosen among the buyers of the main category (buyer_i -1 or a buyer who does not buy it = best total).'''
    cat = get_item_category(item_id)
    base = convert_sell_scorepoints_str_list(items.data[item_id*items.R_LENGTH+items.C_SELL_SCOREPOINTS], amount)
    def parts(b):
        return [(c, v, _code_factor(b, c, cat, v)) for c, v in base]   # the saturation counts the value of this code only
    sellable = get_sellable_buyers(cat)
    if buyer_i in sellable:
        return buyer_i, parts(buyer_i)
    best = max(sellable, key=lambda b: (sum(v * f for _, v, f in parts(b)), -b))
    return best, parts(best)

def get_item_code_demand(item_id: int, buyer_i: int) -> tuple:
    '''(buyer index, [(code, market factor)]) for the market list: without the size of the item itself, so the same firm shows the same demand for every product.'''
    b, parts = get_item_code_factors(item_id, 1, buyer_i)
    cat = get_item_category(item_id)
    return b, [(c, _code_factor(b, c, cat, 0)) for c, _, _ in parts]

def get_item_sell_offer(item_id: int, amount: int, buyer_i: int) -> tuple:
    '''(buyer index, [(code, value)], moral code, moral value) for amount items.'''
    b, parts = get_item_code_factors(item_id, amount, buyer_i)
    vals = [(c, int(round(v * f))) for c, v, f in parts]
    mcode, mval = _moral_surcharge(b, sum(v for _, v in vals))
    return b, vals, mcode, mval

WEAPON_STATE_SELL_FACTOR = {weapon_states.CLEAN: 1.0, weapon_states.DIRTY: 0.8, weapon_states.BROKEN: 0.4}

def get_weapon_sell_offer(storage_index: int, buyer_i: int) -> tuple:
    '''storage_index = row index in weapons_storage. Returns (buyer index, [(code, value)], moral code, moral value).'''
    r = localdata.WEAPONS_STORAGE_R_LENGTH
    row = localdata.weapons_storage[storage_index*r:(storage_index+1)*r]
    wid = row[localdata.WEAPONS_STORAGE_C_WEAPON_ID]
    upgrades = row[localdata.WEAPONS_STORAGE_C_ASSAULT_LVL] + row[localdata.WEAPONS_STORAGE_C_ACCURACY_LVL] + row[localdata.WEAPONS_STORAGE_C_STEALTH_LVL]
    own_factor = 0.5 * WEAPON_STATE_SELL_FACTOR.get(row[localdata.WEAPONS_STORAGE_C_WEAPON_STATE], 0.8) * (1 + 0.1 * upgrades)
    price = RessourcePrice(weapons.data[wid*weapons.R_LENGTH+weapons.C_RESSOURCE_PRICE]).dict_pricelist
    base_value = sum(price.values()) * own_factor
    b, factor = resolve_buyer(get_weapon_category(wid), buyer_i, base_value)
    vals = [(c, max(1, int(round(v * own_factor * factor)))) for c, v in price.items()]
    mcode, mval = _moral_surcharge(b, sum(v for _, v in vals))
    return b, vals, mcode, mval, base_value

def sell_weapon_from_storage(storage_index: int, buyer_i: int) -> tuple:
    '''Sells one stored weapon, credits the score surpluses. Returns (weapon id, buyer index, [(code, value)], moral code, moral value).'''
    r = localdata.WEAPONS_STORAGE_R_LENGTH
    wid = localdata.weapons_storage[storage_index*r+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
    b, vals, mcode, mval, base_value = get_weapon_sell_offer(storage_index, buyer_i)
    book_market_sale(b, get_weapon_category(wid), base_value)
    apply_competitor_penalty(b, get_weapon_category(wid))
    grow_by_delivery(b, get_weapon_category(wid), sum(v for _, v in vals))
    for c, v in vals:
        add_score_surplus(c, v, f"SOLD WEAPONS ({buyers.name(b)})")
    add_score_surplus(mcode, mval, f"MORAL BONUS ({buyers.name(b)})")
    del localdata.weapons_storage[storage_index*r:(storage_index+1)*r]
    return wid, b, vals, mcode, mval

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

def rule_slots() -> list:
    '''Slot ids of the active rules in the order they are shown (position + 1 = shown rule number).'''
    rlen = localdata.UNLOCKINGS_R_LENGTH
    flat = get_unlockings_filter(unlocking_types.RULE_IN_TEXT)
    return [flat[i+localdata.UNLOCKINGS_C_SLOT_ID] for i in range(0, len(flat), rlen)]

def rule_number(slot_id: int) -> str:
    '''Shown number of a rule (list position), so references in texts stay right when rules are added/removed.'''
    slots = rule_slots()
    return str(slots.index(slot_id) + 1) if slot_id in slots else "?"

def update_rules_text():
    import re
    rules_text_unlocked = get_unlockings_filter(unlocking_types.RULE_IN_TEXT)

    rlen = localdata.UNLOCKINGS_R_LENGTH
    rpointer = 0

    localdata.current_rules_text.clear()
    for val in rules_text_unlocked:
        if rpointer == localdata.UNLOCKINGS_C_VALUE_ID:
            # {rule:SLOT} in a rule text = the shown number of the rule with that slot id
            localdata.current_rules_text.append(re.sub(r"\{rule:(\d+)\}", lambda m: rule_number(int(m.group(1))), val) if isinstance(val, str) else val)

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
        else:
            localdata.acked_unlockings.extend([row[localdata.CHANGED_UNLOCKINGS_C_TYPE], row[localdata.CHANGED_UNLOCKINGS_C_SLOT_ID], row[localdata.CHANGED_UNLOCKINGS_C_VALUE_ID]])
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
    if localdata.rebel_active or localdata.squad_phase:
        # (a civilian has no jobs) the old jobs are gone in the squad phase (squads are handled by RMU_SQUAD_SELECT)
        localdata.job_offerings.clear()
        localdata.current_team_id = teams.NO_TEAM
        return True
    if localdata.teams_destroyed:
        # after the raid without squad the job page stays: the remaining offers can still be taken, but no new ones appear
        dj = localdata.job_offerings
        keep = []
        for i in data_iterate_index(dj, localdata.JOB_OFFERINGS_R_LENGTH):
            tid = dj[i]
            fb = buyers.job_firm_of(tid)
            if fb >= 0 and not firm_exists(fb):
                continue
            ti = tid*teams.R_LENGTH
            if teams.data[ti+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA] != None and teams.data[ti+teams.C_LAMBDA_CONDITION](*get_score_values_types_rawstr(teams.data[ti+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA])):
                keep.extend(dj[i:i+localdata.JOB_OFFERINGS_R_LENGTH])
        dj[:] = keep
        if localdata.current_team_id != teams.NO_TEAM and not any(dj[i] == localdata.current_team_id for i in data_iterate_index(dj, localdata.JOB_OFFERINGS_R_LENGTH)):
            localdata.current_team_id = teams.NO_TEAM
            return False
        return True
    dj = localdata.job_offerings
    # ids offered before this update (job_offerings is saved, so this also holds across sessions)
    previously_offered = set(dj[i] for i in data_iterate_index(dj, localdata.JOB_OFFERINGS_R_LENGTH))
    dj.clear()
    # Check for job offerings
    for i in data_iterate_index(teams.data, teams.R_LENGTH):
        if teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA] != None and teams.data[i+teams.C_LAMBDA_CONDITION](*get_score_values_types_rawstr(teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA])):
            team_id = i//teams.R_LENGTH
            fb = buyers.job_firm_of(team_id)
            if fb >= 0 and not firm_exists(fb):
                if localdata.firms_dissolved or localdata.round_number < buyers.JOB_FIRM_ROUND.get(fb, 0):
                    continue
                localdata.firms_founded[str(fb)] = localdata.round_number   # the first qualifying job founds its firm
            dj.append(team_id)
            dj.append(teams.data[i+teams.C_NAME])
            dj.append(teams.data[i+teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA])
            dj.append(teams.data[i+teams.C_COSMETIC_PATCH_ID_UNLOCK])
            # notify only for offers that were not in the previous list
            if team_id not in previously_offered:
                localdata.job_offerings_notification = True
    # Check if you still qualified for current job
    i = localdata.current_team_id*teams.R_LENGTH
    own_firm = buyers.job_firm_of(localdata.current_team_id)
    if own_firm >= 0 and not firm_exists(own_firm):
        localdata.current_team_id = teams.NO_TEAM
        return False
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

def visible_squad_ids() -> list:
    '''All squad ids the player may see. Exiled players do not know the normal base squads (generated and exile squads stay visible).'''
    hidden = squads.NORMAL_ONLY_IDS if localdata.exiled else ()
    return [i for i in range(squads.data.__len__() // squads.R_LENGTH) if i not in hidden]

def get_joinable_squad_ids() -> list:
    '''Alive squads whose requirement is met. If none of the alive squads qualifies, all alive squads are open
    (otherwise a surviving player could get stuck after a death reset the per-life scores).'''
    visible = visible_squad_ids()
    alive = [sid for sid in localdata.squads_alive if sid in visible]
    met = [sid for sid in alive if squad_condition_is_met(sid)]
    return met if (met or not localdata.squad_phase) else alive

def squad_phase_is_reachable() -> bool:
    '''High MLK or AS and at least one squad whose requirement is met.'''
    high = max(get_score_value("MLK") or 0, get_score_value("AS") or 0) >= squads.HIGH_SCORE_THRESHOLD
    return high and any(squad_condition_is_met(i) for i in visible_squad_ids())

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

def peaceful_contact_possible() -> bool:
    '''No raid yet, but the player is so quiet (low BR) that Skell never finds him: the squads come to him instead.'''
    return not localdata.teams_destroyed and (get_score_value("BR") or 0) < squads.PEACEFUL_BR_MAX

def squad_contact_due() -> bool:
    '''After the raid a squad contacts the player as soon as one would take him in (no dice, automatic).'''
    if localdata.rebel_active or localdata.squad_phase or not squad_phase_is_reachable():
        return False
    return bool(localdata.teams_destroyed)

def squad_offer_available() -> bool:
    '''Quiet player without raid: a permanent menu entry lets him join the squad phase whenever he wants.'''
    if localdata.rebel_active or localdata.squad_phase or not squad_phase_is_reachable():
        return False
    return peaceful_contact_possible()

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
    lb = localdata.rebel_lb
    mlk = get_score_value("MLK") or 0
    if act == 0:
        value, threshold, page = lb, rebel.HUNTED_LB_THRESHOLD, "RMU_REBEL_HUNTED"
    elif act == 1:
        value, threshold, page = mlk, rebel.NETWORK_MLK_THRESHOLD, "RMU_REBEL_NETWORK"
    elif act == 2:
        value, threshold, page = lb, rebel.FINALE_LB_THRESHOLD, "RMU_REBEL_FINALE"
    else:
        return None
    # deterministic: reaching the threshold triggers the act (the player can not see the exact progress, so a dice roll would punish him)
    return page if value >= threshold else None

def rebel_progress_hint() -> str:
    '''Vague, spoiler-free feeling for how close the next story act is . Empty if none.'''
    if not localdata.rebel_active:
        return ""
    act = localdata.rebel_act
    if act == 0:
        value, threshold, what = localdata.rebel_lb, rebel.HUNTED_LB_THRESHOLD, "clear outposts with REPORT CLEARANCE"
    elif act == 1:
        value, threshold, what = get_score_value("MLK") or 0, rebel.NETWORK_MLK_THRESHOLD, "take down enemies with headshots and close combat"
    elif act == 2:
        value, threshold, what = localdata.rebel_lb, rebel.FINALE_LB_THRESHOLD, "clear many outposts with REPORT CLEARANCE"
    else:
        return ""
    ratio = value / threshold if threshold else 0
    if ratio >= 1:
        feel = "It will happen with your next report"
    elif ratio >= 0.9:
        feel = "Something is about to happen, any moment now"
    elif ratio >= 0.75:
        feel = "Something is going to happen soon"
    elif ratio >= 0.5:
        feel = "People start to notice you"
    elif ratio >= 0.25:
        feel = "A few whispers about you"
    else:
        feel = "Nobody cares about you yet"
    return f"{feel} ({what})"

def rebel_heat_hint() -> str:
    '''Warning for the rebel: the heat only drops when time passes (timeskip in the bivouac). Empty while it is harmless.'''
    if not localdata.rebel_active or localdata.rebel_heat <= rebel.DETECT_FREE_ACTIONS // 2:
        return ""
    if localdata.rebel_heat <= rebel.DETECT_FREE_ACTIONS:
        return "SKELL TECH GETS RESTLESS. SKIP AT LEAST ONE DAY IN A BIVOUAC TO LAY LOW"
    return "SKELL TECH IS ON YOUR TRAIL! SKIP AT LEAST ONE DAY IN A BIVOUAC NOW, THEN CONFIRM [LAY LOW]"

def rebel_lay_low() -> None:
    localdata.rebel_heat = 0
    localdata.report_clearances = 0
    save_localdata_to_file()

def rebel_detection_chance(actions: int) -> float:
    '''Chance that Skell Tech notices the rebel for a report with this many action points (kills + weighted clearances).'''
    return min(rebel.DETECT_MAX, max(0, actions - rebel.DETECT_FREE_ACTIONS) * rebel.DETECT_STEP)

def rebel_detection_roll() -> str | None:
    '''Called once per report while the rebel is played. Returns None, "arrest" or "execution".
    An arrest is applied here (resources taken, counted in captures); the execution is carried out by the page.'''
    if not localdata.rebel_active:
        localdata.report_clearances = 0
        return None
    actions = localdata.kills_surplus + localdata.report_clearances * rebel.DETECT_OUTPOST_WEIGHT
    localdata.report_clearances = 0
    warned = localdata.rebel_heat > rebel.DETECT_FREE_ACTIONS // 2   # was a warning visible in the menu before this report?
    localdata.rebel_heat += actions
    if not warned and localdata.rebel_heat > rebel.DETECT_FREE_ACTIONS:
        # never strike without a warning: this report only raises the alarm, the next one can be risky
        localdata.rebel_heat = rebel.DETECT_FREE_ACTIONS + 1
        return None
    if random.random() >= rebel_detection_chance(localdata.rebel_heat):
        return None
    localdata.rebel_heat = 0   # after an arrest the trail is cold; an execution ends this person anyway
    if localdata.captures >= rebel.MAX_ARRESTS:
        return "execution"
    localdata.captures += 1
    for t in ("CL", "CNTR", "TCH"):
        set_score(t, int((get_score_value(t) or 0) * (1 - rebel.ARREST_LOSS_FRACTION)))
    compute_scores()
    unblock_unlockings()
    update_rules_text()
    return "arrest"

def rebel_hunted_apply() -> None:
    '''Act 1: Skell Tech destroys part of the resources of the rebel. He survives.'''
    for t in ("CL", "CNTR", "TCH"):
        v = get_score_value(t) or 0
        set_score(t, int(v * (1 - rebel.HUNTED_LOSS_FRACTION)))
    localdata.rebel_act = 1
    localdata.rebel_lb = 0
    compute_scores()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def rebel_network_apply() -> None:
    '''Act 2: the rebel joins a resistance cell, drone and night vision are unlocked for him.'''
    localdata.rebel_act = 2
    localdata.rebel_lb = 0   # the finale counts the outposts cleared since the network act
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
    new_person = switch_character()  # True: the operative is gone (operative_died), a fresh person was created
    localdata.rebel_stash = {}
    localdata.rebel_unlocked = False
    localdata.rebel_retired = True
    if new_person and localdata.generated_squads:
        # the new person goes directly into the squad the rebel just founded
        start_squad_phase()
        join_squad(len(squads.data) // squads.R_LENGTH - 1)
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

def operative_died() -> None:
    '''The operative lost his last squad while the rebel lives on (stash): back to the rebel, the operative is gone.
    The rebel founds a new squad at his finale, a new person follows then (see rebel_retire).'''
    switch_character()
    localdata.rebel_stash = {}
    save_localdata_to_file()

# state that belongs to one character (everything else, like the round number, is shared)
PERSONA_KEYS = [
    "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings", "acked_unlockings",
    "team_offerings", "current_team_id", "current_rules_text", "market_cart",
    "weapons_confiscation_cart", "weapons_storage", "job_offerings", "job_offerings_notification",
    "current_teammates", "registered_outposts", "bivouac_region", "kills_pivot_is_set", "headshots_pivot_is_set",
    "kills_pivot", "headshots_pivot", "kills_current", "headshots_current", "kills_surplus", "headshots_surplus",
    "cqc_current", "cqc_pivot", "cqc_pivot_is_set", "reports_survived", "squad_reports",
    "squad_phase", "squads_alive", "current_squad_id", "teams_destroyed", "captures", "exiled", "squad_hint_seen",
    "cover_reports", "teammate_setups", "inherited_conditions", "rebel_act", "rebel_lb", "report_clearances", "rebel_heat", "spawn_region", "switch_previous", "loadout",
    "shares", "own_firms", "firm_supplied", "firm_exclusive",   # personal stocks / own firms / deliveries / contracts (the firm world itself is shared)
]

def _fresh_persona() -> None:
    '''Empty state of a new person (same reset as after a real death).'''
    localdata.bivouac_region = -1
    for k in ("job_offerings", "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings", "acked_unlockings",
              "team_offerings", "current_rules_text", "market_cart", "current_teammates",
              "weapons_confiscation_cart", "weapons_storage", "registered_outposts", "squads_alive",
              "inherited_conditions"):
        setattr(localdata, k, [])
    localdata.teammate_setups = {}
    localdata.switch_previous = {}
    localdata.loadout = {}
    localdata.shares = {}
    localdata.own_firms = []
    localdata.firm_supplied = {}
    localdata.firm_exclusive = {}
    localdata.job_offerings_notification = False
    localdata.kills_pivot_is_set = localdata.headshots_pivot_is_set = localdata.cqc_pivot_is_set = False
    localdata.kills_pivot = localdata.headshots_pivot = localdata.kills_current = localdata.headshots_current = 0
    localdata.kills_surplus = localdata.headshots_surplus = 0
    localdata.cqc_current = localdata.cqc_pivot = 0
    localdata.reports_survived = 0
    localdata.squad_reports = 0
    localdata.current_team_id = teams.NO_TEAM
    localdata.squad_phase = False
    localdata.teams_destroyed = False
    localdata.raid_round = -1000
    localdata.captures = 0
    localdata.exiled = False
    localdata.rebel_act = 0
    localdata.rebel_lb = 0
    localdata.report_clearances = 0
    localdata.rebel_heat = 0
    localdata.cover_reports = 0
    localdata.squad_hint_seen = False
    localdata.current_squad_id = -1

def _random_from_set(set_id: int) -> int:
    d = cosmetic_random_sets.data
    r = cosmetic_random_sets.R_LENGTH
    vals = [d[i*r+cosmetic_random_sets.C_COSMETIC_VALUE] for i in range(d.__len__() // r) if d[i*r+cosmetic_random_sets.C_SET_ID] == set_id]
    return random.choice(vals)

HAIR_WHITE_REPORTS = 40   # reports a person must survive (and be in the squad phase) until the hair turns white

def age_person_after_report() -> bool:
    '''Counts a survived report. The hair turns white once the person survived HAIR_WHITE_REPORTS reports AND reached the squad phase
    (the transition from pre-squad / rebel status). True exactly when the hair just turned white.'''
    localdata.reports_survived += 1
    if localdata.squad_phase and localdata.current_squad_id >= 0:
        localdata.squad_reports += 1
    if localdata.reports_survived < HAIR_WHITE_REPORTS or not localdata.squad_phase:
        return False
    t = localdata.unlocking_scoretable
    R = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    for i in range(0, t.__len__(), R):
        if t[i] == unlocking_types.COSMETIC and t[i+1] == unlocking_conditions.BASE and t[i+2] == cosmetic_slots.HAIR_COLOR:
            if t[i+3] == cosmetics.HAIR_COLOR_WHITE:
                return False
            t[i+3] = cosmetics.HAIR_COLOR_WHITE
            return True
    return False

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

def _compute_pending_from_previous(old_unlockings: list) -> None:
    '''The setup of the previous person counts as the acknowledged one (the game still shows it); the shared world parameters
    and the weapon permissions (no update line in the menu) count as seen. Everything else that differs is pending and gets an
    "old -> new" entry in switch_previous. Call after the new unlockings were computed.'''
    from gamedata import settings
    WP = range(settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE + 1)
    R = localdata.UNLOCKINGS_R_LENGTH
    C_T, C_S, C_V = localdata.UNLOCKINGS_C_TYPE, localdata.UNLOCKINGS_C_SLOT_ID, localdata.UNLOCKINGS_C_VALUE_ID
    old_values = {(old_unlockings[i+C_T], old_unlockings[i+C_S]): old_unlockings[i+C_V] for i in range(0, len(old_unlockings), R)}
    acked = dict(old_values)
    for i in range(0, len(localdata.unlockings), R):
        t, sl, v = localdata.unlockings[i+C_T], localdata.unlockings[i+C_S], localdata.unlockings[i+C_V]
        if t in (unlocking_types.WEAPON_BUY_PERMISSION, unlocking_types.WEAPON_USAGE_PERMISSION, unlocking_types.WEAPON_ATTACHEMENT_PERSMISSON) \
                or (t == unlocking_types.SETTING and sl in WP):
            acked[(t, sl)] = v
    localdata.acked_unlockings = [x for k, v in acked.items() for x in (k[0], k[1], v)]
    rebuild_changed_unlockings()
    localdata.switch_previous = {}   # entries of earlier switches are stale
    for i in range(0, len(localdata.changed_unlockings), R):
        t, sl, v = localdata.changed_unlockings[i+C_T], localdata.changed_unlockings[i+C_S], localdata.changed_unlockings[i+C_V]
        localdata.switch_previous[f"{t},{sl}"] = [old_values.get((t, sl), -1), v]

def switch_character() -> bool:
    '''Swaps the played character (squad operative <-> rebel civilian). Returns True if a NEW person was created
    (the kill pivots must be entered), False if a saved character continues.
    Cosmetics/settings that differ from the left person show up as pending changes in the updates pages.'''
    import copy
    # the person we leave stays at a bivouac in the region the player is in right now
    unblock_unlockings()   # the left person's setup must be current (conditions may have changed since the last calculation)
    localdata.bivouac_region = localdata.current_region if localdata.current_region >= 0 else -1
    old_stash = localdata.rebel_stash
    new_persona = bool(not old_stash)
    current = {k: copy.deepcopy(getattr(localdata, k)) for k in PERSONA_KEYS}
    if new_persona:
        _fresh_persona()
        # the rebel starts where the settlements of the people are
        localdata.spawn_region = random.choice(rebel.REBEL_SPAWN_REGIONS)
    else:
        shared_raid_round = localdata.raid_round   # _fresh_persona resets it, but a restored person must not touch it
        _fresh_persona()
        localdata.raid_round = shared_raid_round
        defaults = {k: copy.deepcopy(getattr(localdata, k)) for k in PERSONA_KEYS}   # empty state of a person
        for k in PERSONA_KEYS:
            # stashes saved by older versions may lack newer keys -> fresh default, never the left person's value
            setattr(localdata, k, copy.deepcopy(old_stash[k]) if k in old_stash else defaults[k])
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
    _compute_pending_from_previous(current["unlockings"])
    update_rules_text()
    save_localdata_to_file()
    return new_persona

def world_param_changes(old_unlockings: list) -> list:
    '''World parameters whose value differs between old_unlockings and the current unlockings: [(title, old, new), ...]'''
    from gamedata import settings, setting_states
    WP = range(settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE + 1)
    R = localdata.UNLOCKINGS_R_LENGTH
    C_T, C_S, C_V = localdata.UNLOCKINGS_C_TYPE, localdata.UNLOCKINGS_C_SLOT_ID, localdata.UNLOCKINGS_C_VALUE_ID
    old = {old_unlockings[i+C_S]: old_unlockings[i+C_V] for i in range(0, len(old_unlockings), R)
           if old_unlockings[i+C_T] == unlocking_types.SETTING and old_unlockings[i+C_S] in WP}
    sname = lambda v: setting_states.data[v*setting_states.R_LENGTH+setting_states.C_NAME]
    out = []
    for i in range(0, len(localdata.unlockings), R):
        slot = localdata.unlockings[i+C_S]
        if localdata.unlockings[i+C_T] == unlocking_types.SETTING and slot in old and old[slot] != localdata.unlockings[i+C_V]:
            out.append((settings.data[slot*settings.R_LENGTH+settings.C_TITLE], sname(old[slot]), sname(localdata.unlockings[i+C_V])))
    return out

def carry_previous_setup(old_unlockings: list) -> None:
    '''After a death with a new person (restart / revive without capture): the setup of the dead person counts as the
    acknowledged one, so the compare screens show "old -> new" for everything that differs (same as after a character switch).
    World parameters and weapon permissions count as seen. Call after the new unlockings were computed.'''
    _compute_pending_from_previous(old_unlockings)

def next_page_after_round(default: str, consume_cover: bool = True, after_report: bool = True) -> str:
    '''Page after a report / game start: the raid page if the raid happens, the squad contact if it is due, otherwise the default.'''
    if default == "RMU_MENUE" and localdata.switch_pending:
        return "RMU_REGION_ASK"   # the last report before a character switch is done: no events, on with the switch
    if default == "RMU_MENUE":
        if squad_contact_due():
            from pages.page_data import RMU_SKELL_RAID
            # skips the raid story, goes on with the squads
            RMU_SKELL_RAID.step = RMU_SKELL_RAID.CONTACT_STEP
            return "RMU_SKELL_RAID"
        if skell_raid_roll(consume_cover):
            return "RMU_SKELL_RAID"
        if squad_hint_roll():
            return "RMU_SQUAD_HINT"
        if after_report and rebel_roll():   # the awakening counts reports, not game starts
            return "RMU_REBEL_STORY"
        act_page = rebel_act_page()
        if act_page:
            return act_page
    return default

def next_page_after_chain_page(next_id: str) -> str:
    '''For pages shown between the sell summary and the menu (firm news etc.): the rebel story act must not be skipped.'''
    if next_id == "RMU_MENUE" and not localdata.switch_pending:
        return rebel_act_page() or next_id
    return next_id

def start_page_after_load() -> str:
    '''Page after the game start: squad choice if a squad is missing, else maybe the raid, else the menu.'''
    if localdata.weapons_instruction_pending and not (localdata.kills_pivot_is_set and localdata.headshots_pivot_is_set and localdata.cqc_pivot_is_set):
        # restart in the middle of the entries of a new person: the page chain lives in module globals, rebuild it
        from pages.page_data import REGISTER_KILLS_PIVOT, REGISTER_HEADSHOTS_PIVOT, REGISTER_CQC_PIVOT
        REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
        REGISTER_HEADSHOTS_PIVOT.next_id = "REGISTER_CQC_PIVOT"
        REGISTER_CQC_PIVOT.next_id = "RMU_OPERATOR_DIED_WEAPONS"
        if not localdata.kills_pivot_is_set:
            return "REGISTER_KILLS_PIVOT"
        return "REGISTER_HEADSHOTS_PIVOT" if not localdata.headshots_pivot_is_set else "REGISTER_CQC_PIVOT"
    if localdata.weapons_instruction_pending:
        return "RMU_OPERATOR_DIED_WEAPONS"   # all entries done, only the weapons instruction is left
    if localdata.switch_pending:
        # restart between the last market sale and the region question: re-arm the switch step
        from pages.page_data import RMU_REBEL_SWITCH
        RMU_REBEL_SWITCH.prepare_region_ask()
        return "RMU_REGION_ASK"
    if localdata.squad_phase and localdata.current_squad_id == -1:
        return "RMU_SQUAD_SELECT"
    return next_page_after_round("RMU_MENUE", consume_cover=False, after_report=False)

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

# shown only for ACTIVE levels (so nothing is spoiled in advance)
_WORLD_EFFECT_TEXT = {
    unlocking_conditions.WORLD_PARAMS_LVL_1_REBELLS: "enemy drones appear",
    unlocking_conditions.WORLD_PARAMS_LVL_2_REBELLS: "the resistance is active",
    unlocking_conditions.WORLD_PARAMS_LVL_3_REBELLS: "Skell fights back: Amber Sky, resistance suppressed",
    unlocking_conditions.WORLD_PARAMS_LVL_1_SKELL: "helicopter patrols",
    unlocking_conditions.WORLD_PARAMS_LVL_2_SKELL: "Azrael patrols",
    unlocking_conditions.WORLD_PARAMS_LVL_3_SKELL: "Amber Sky",
    unlocking_conditions.MLK_WORLD_LVL_1: "helicopter patrols",
    unlocking_conditions.MLK_WORLD_LVL_2: "Azrael patrols",
    unlocking_conditions.MLK_WORLD_LVL_3: "enemy drones appear",
    unlocking_conditions.MLK_WORLD_LVL_4: "Amber Sky",
}

def get_world_conditions_text() -> str:
    '''Spoiler-free overview of the world levels: threshold per level, which are active (effects are not named).'''
    uc = unlocking_conditions
    f = uc.WORLD_HOLD_FACTOR
    tracks = [("rebels", "REBEL INFLUENCE", "CV"), ("skell", "SKELL INFLUENCE", "BR"), ("killer", "MERCILESS KILLER", "MLK")]
    amber_sky = any(c in localdata.held_world_conds for c in (uc.WORLD_PARAMS_LVL_3_REBELLS, uc.WORLD_PARAMS_LVL_3_SKELL, uc.MLK_WORLD_LVL_4))
    shifts = get_world_size_shifts()
    out = "WORLD LEVELS (checked after every report)\n"
    for kind, title, score in tracks:
        out += f"[{title}]\n"
        lvl = 0
        for cid, (k, mn, ratio) in uc.WORLD_LEVEL_TABLE.items():
            if k != kind:
                continue
            lvl += 1
            mn, ratio = mn*shifts[kind], ratio*shifts[kind]   # the firm sizes of Skell/Sentinel move the thresholds
            held = cid in localdata.held_world_conds
            need = f"{score} >= {mn:g}, " if mn else ""
            ratio_txt = f"{ratio*100:g}% of CV" if kind == "killer" else f"ratio {ratio:.2f}"
            effect = f" -> {_WORLD_EFFECT_TEXT[cid]}" if held and cid in _WORLD_EFFECT_TEXT else ""
            if held and cid == uc.WORLD_PARAMS_LVL_2_REBELLS and amber_sky:
                effect = " -> the resistance is suppressed by Amber Sky"
            out += f"  LVL {lvl}: {need}{ratio_txt}  [{'ACTIVE' if held else 'inactive'}]{effect}\n"
    out += f"A level stays active until the values fall below {round(f*100)}% of its thresholds.\n"
    out += "Big firms lower these thresholds, shrunken firms raise them.\n"
    return out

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

def dissolve_firms() -> None:
    '''Raid start: the founded firms are deleted for good, their whole value is split between Skell and Sentinel.'''
    if localdata.firms_dissolved:
        return
    total = sum(get_firm_size(b) for b in get_active_buyers() if b >= 2)
    localdata.firms_dissolved = True
    localdata.shares.clear()
    localdata.firm_penalty.clear()
    for b in (0, 1):
        # growth that raises the firm size by half of the loot
        grow_buyer(b, total / 2 * 1000 / (buyers.size(b) * buyers.growth_rate(b)))

RAID_COOLDOWN = 8   # reports until the raid aftermath has cooled down

def raid_is_fresh() -> bool:
    return localdata.round_number - localdata.raid_round < RAID_COOLDOWN

def dissolve_team_after_raid() -> None:
    '''Raid without squad: the group the player worked for was arrested, the current team is gone.'''
    localdata.teams_destroyed = True
    localdata.raid_round = localdata.round_number
    localdata.newgen_start = localdata.round_number + RAID_COOLDOWN
    dissolve_firms()
    remember_team_rewards()
    localdata.current_team_id = teams.NO_TEAM
    localdata.current_teammates.clear()
    update_job_and_offerings()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def start_squad_phase() -> None:
    localdata.squad_phase = True
    if localdata.newgen_start < 0:
        localdata.newgen_start = localdata.round_number   # the post-wipe phase counts as already simulated: newgen firms may appear right away
    dissolve_firms()
    remember_team_rewards()
    localdata.squads_alive = visible_squad_ids()
    localdata.current_squad_id = -1
    localdata.current_team_id = teams.NO_TEAM
    localdata.current_teammates.clear()
    update_job_and_offerings()
    unblock_unlockings()
    update_rules_text()
    save_localdata_to_file()

def join_squad(squad_id: int) -> None:
    localdata.current_squad_id = squad_id
    localdata.squad_reports = 0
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
    localdata.squad_reports = 0
    localdata.current_teammates.clear()

SAVE_FILE = _os.path.join(app_dir(), "save_data.yml")
SAVE_BACKUP_FILE = _os.path.join(app_dir(), "save_data.yml.bak")

# (localdata attribute names that are persisted)
SAVE_KEYS = [
    "score", "score_surpluses", "unlocking_scoretable", "unlockings", "changed_unlockings", "acked_unlockings",
    "team_offerings", "current_team_id", "current_rules_text", "spawn_region", "market_cart",
    "weapons_confiscation_cart", "weapons_storage", "job_offerings", "job_offerings_notification",
    "current_teammates", "registered_outposts", "bivouac_region", "kills_pivot_is_set", "headshots_pivot_is_set",
    "kills_pivot", "headshots_pivot", "kills_current", "headshots_current", "kills_surplus", "headshots_surplus", "cqc_current", "cqc_pivot", "cqc_pivot_is_set", "reports_survived", "squad_reports",
    "cosmetic_id_version", "round_number", "market_saturation", "buyer_growth", "buyer_growth_hist", "firms_founded", "firms_dissolved", "shares", "firm_penalty", "firms_taken", "firms_raided", "newgen_firms", "newgen_target", "newgen_start", "firms_declined", "firm_crisis", "firm_supplied", "firms_replace", "firm_embargo", "firm_exclusive", "help_unlocked", "own_firms",
    "squad_phase", "squads_alive", "current_squad_id", "teams_destroyed", "raid_round", "captures", "exiled", "squad_hint_seen", "cover_reports", "teammate_setups", "inherited_conditions",
    "generated_squads", "rebel_inherited_look", "rebel_retired", "rebel_cooldown", "rebel_unlocked", "rebel_active", "rebel_stash", "rebel_act", "rebel_lb", "report_clearances", "rebel_heat", "switch_previous", "current_region", "loadout", "switch_pending", "weapons_instruction_pending", "held_world_conds", "dev_mode", "not_owned_weapons", "not_owned_cosmetics", "locked_conditions"
]

_save_executor = None
_save_futures = []

def _write_save(data: dict) -> bool:
    import os
    try:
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

_sell_snapshot = None

def take_sell_snapshot(extra: dict = None) -> None:
    '''Remembers the whole saved state (before the sale is booked), so the kill entry screens can jump back to the market.'''
    global _sell_snapshot
    _sell_snapshot = {"local": copy.deepcopy({k: getattr(localdata, k) for k in SAVE_KEYS}),
                      "sources": list(score_sources), "extra": copy.deepcopy(extra or {})}

def restore_sell_snapshot() -> dict:
    '''Puts the state back (lists / dicts in place) and returns the extra data given to take_sell_snapshot.'''
    global _sell_snapshot
    snap, _sell_snapshot = _sell_snapshot, None
    if snap is None:
        return {}
    for k, v in snap["local"].items():
        cur = getattr(localdata, k, None)
        if isinstance(cur, list) and isinstance(v, list):
            cur[:] = v
        elif isinstance(cur, dict) and isinstance(v, dict):
            cur.clear(); cur.update(v)
        else:
            setattr(localdata, k, v)
    score_sources[:] = snap["sources"]
    return snap["extra"]

def save_localdata_to_file(wait: bool = False) -> bool:
    '''
    Saves atomically (temp file + replace) and keeps the previous save as .bak.
    The state is copied right away, the (slow) writing runs in a background thread (one at a time, in order),
    so the game does not wait. wait=True blocks until it is written (used on exit).
    Never raises, so a failing save cannot crash the game.
    '''
    global _save_executor
    import copy
    from concurrent.futures import ThreadPoolExecutor
    try:
        data = copy.deepcopy({k: getattr(localdata, k) for k in SAVE_KEYS})
    except Exception as e:
        print(f"WARNING: could not save ({e})")
        return False
    if _save_executor is None:
        _save_executor = ThreadPoolExecutor(max_workers=1)
    _save_futures[:] = [f for f in _save_futures if not f.done()]
    fut = _save_executor.submit(_write_save, data)
    _save_futures.append(fut)
    return fut.result() if wait else True

def flush_saves() -> None:
    '''Waits until all pending saves are written.'''
    for f in list(_save_futures):
        f.result()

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
    shift_values(localdata.acked_unlockings, 3, 0, 2)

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
        if not localdata.ownership_initialized:
            reset_ownership_to_nothing()
        return False
    for k in SAVE_KEYS:
        if k in data:
            setattr(localdata, k, data[k])
    buyers.rebuild(localdata.newgen_firms)
    if "shares" not in data and "6" in localdata.firms_founded:
        localdata.firms_founded["7"] = localdata.firms_founded.pop("6")   # old save: the intelligence firm moved from row 6 to 7
    # must run before the sync: rows appended by the sync already use the new IDs
    if data.get("cosmetic_id_version", 1) < localdata.COSMETIC_ID_VERSION:
        migrate_cosmetic_ids_to_current_version()
        localdata.cosmetic_id_version = localdata.COSMETIC_ID_VERSION
    register_generated_squads()
    sync_scores_with_scoretypes()
    sync_unlocking_scoretable_with_base()
    return True

def reset_ownership_to_nothing() -> None:
    '''A new player has unlocked nothing yet: every checklist item (weapons and cosmetics) is marked as not owned.'''
    from pages.page_data import RMU_OWNED
    localdata.not_owned_weapons = [it[1] for it in RMU_OWNED.get_items() if it[0] == "w"]
    localdata.not_owned_cosmetics = [it[1] for it in RMU_OWNED.get_items() if it[0] == "c"]
    localdata.locked_conditions = [c for c in range(unlocking_conditions.data.__len__() // unlocking_conditions.R_LENGTH) if unlocking_conditions.is_story_gated(c)]
    localdata.ownership_initialized = True

def peek_dev_mode() -> bool:
    '''Reads only the dev_mode flag from the save (the start screen is shown before the save is loaded).'''
    import os
    if localdata.dev_mode:
        return True
    for path in (SAVE_FILE, SAVE_BACKUP_FILE):
        if os.path.exists(path):
            try:
                return bool(_read_save_file(path).get("dev_mode", False))
            except Exception:
                continue
    return False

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
    dev_mode = localdata.dev_mode   # the easter egg survives a save reset
    not_owned_weapons = list(localdata.not_owned_weapons)       # what the player owns in the game does not change with a new run
    not_owned_cosmetics = list(localdata.not_owned_cosmetics)
    locked_conditions = list(localdata.locked_conditions)
    importlib.reload(localdata)
    localdata.skip_load = skip_load
    localdata.dev_mode = dev_mode
    localdata.not_owned_weapons = not_owned_weapons
    localdata.not_owned_cosmetics = not_owned_cosmetics
    localdata.locked_conditions = locked_conditions
    localdata.ownership_initialized = True   # keep what the player already ticked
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
    best = _best_attachements(rows, assault_lvl, accuracy_lvl, stealth_lvl)
    lines = []
    for at_type in sorted(best):
        tname = weapon_attachement_types.data[at_type*weapon_attachement_types.R_LENGTH+weapon_attachement_types.C_NAME]
        aname = weapon_attachements.data[best[at_type][1]*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME]
        lines.append(f"[{tname.upper()}]: {aname.upper()}")
    return lines

def _best_attachements(rows, assault_lvl: int, accuracy_lvl: int, stealth_lvl: int) -> dict:
    levels = {weapon_upgrade_types.ASSAULT: assault_lvl, weapon_upgrade_types.ACCURACY: accuracy_lvl, weapon_upgrade_types.STEALTH: stealth_lvl}
    best = {}  # attachement type id -> (order, attachement id)
    for v in data_iterate_set(rows, weapon_supported_attachements.R_LENGTH):
        at_type = v[weapon_supported_attachements.C_ATTACHEMENT_TYPE]
        order = v[weapon_supported_attachements.C_UPGRADE_ORDER_NUM]
        if levels.get(v[weapon_supported_attachements.C_UPGRADE_TYPE], 0) >= v[weapon_supported_attachements.C_UPGRADE_LVL_TO_REACH] and best.get(at_type, (-1,))[0] < order:
            best[at_type] = (order, v[weapon_supported_attachements.C_ATTACHEMENT_ID])
    return best

def get_weapon_attachment_ids(weapon_id: int, assault_lvl: int = 0, accuracy_lvl: int = 0, stealth_lvl: int = 0) -> list:
    '''Attachement ids belonging to the lines of get_weapon_attachment_lines (empty for weapons without attachement data).'''
    rows = data_filter(weapon_supported_attachements.data, weapon_supported_attachements.R_LENGTH, weapon_supported_attachements.C_WEAPON_ID, weapon_id) if weapon_id >= 0 else []
    best = _best_attachements(rows, assault_lvl, accuracy_lvl, stealth_lvl) if rows.__len__() else {}
    return [best[t][1] for t in sorted(best)]

def get_weapon_levels_from_attachements(weapon_id: int, att_ids: list) -> tuple:
    '''(assault, accuracy, stealth) level of a weapon, derived from the attachements it wears (highest level any worn attachement needs).'''
    lv = {weapon_upgrade_types.ASSAULT: 0, weapon_upgrade_types.ACCURACY: 0, weapon_upgrade_types.STEALTH: 0}
    rows = data_filter(weapon_supported_attachements.data, weapon_supported_attachements.R_LENGTH, weapon_supported_attachements.C_WEAPON_ID, weapon_id) if weapon_id >= 0 else []
    for v in data_iterate_set(rows, weapon_supported_attachements.R_LENGTH):
        if v[weapon_supported_attachements.C_ATTACHEMENT_ID] in att_ids:
            t = v[weapon_supported_attachements.C_UPGRADE_TYPE]
            lv[t] = max(lv.get(t, 0), v[weapon_supported_attachements.C_UPGRADE_LVL_TO_REACH])
    return (lv[weapon_upgrade_types.ASSAULT], lv[weapon_upgrade_types.ACCURACY], lv[weapon_upgrade_types.STEALTH])


# ---------------- Own firms ----------------

def own_max_size(f: dict) -> float:
    return tf.OFFSHORE_MAX_SIZE if f["offshore"] else tf.MAX_SIZE

def own_need(f: dict) -> float:
    return f["size"] * tf.FEED_RATE * tf.KINDS[f["kind"]][2]

def own_stock_firms() -> list:
    '''Good firms the player controls (at least OWN_SHARE % of the shares). Derived, so selling below the limit ends it at once.'''
    return [b for b in get_active_buyers() if b >= 2 and str(b) not in localdata.firms_taken and get_shares(b) >= tf.OWN_SHARE]

def own_feed_stock_firm(b: int, amount: int = tf.FEED_STEP) -> str:
    if b not in own_stock_firms():
        return f"THIS FIRM IS NO LONGER YOURS (UNDER {tf.OWN_SHARE}%)"
    if not check_score_values_price_buyable_rawstr(f"BR:{amount}"):
        return "NOT ENOUGH BR"
    subtract_from_scores_rawstr(f"BR:{amount}")
    grow_buyer(b, amount * tf.CONTROL_GROW)
    return f"FED {amount} BR TO {buyers.name(b)}"

def own_input_type(f: dict) -> str:
    return tf.KINDS[f["kind"]][1]

def own_external_firms(f: dict) -> list:
    '''Good firms (not taken by Skell) you hold shares in: their dividends pay part of the BR the own firm eats.'''
    return [b for b in get_active_buyers() if b >= 2 and str(b) not in localdata.firms_taken and (localdata.rebel_active or get_shares(b) > 0)]   # the rebel got no gift shares: every good firm feeds him

def own_found_cost(kind: str, offshore: bool) -> tuple:
    m = tf.KINDS[kind][3]
    fee, cap = int(tf.FOUND_FEE * m), int(tf.FOUND_CAPITAL * m)
    if offshore:
        fee, cap = int(fee * tf.OFFSHORE_FEE_MULT), int(cap * tf.OFFSHORE_CAPITAL_MULT)
    return fee, cap

def own_offshore_available() -> bool:
    return any(buyers.is_offshore(b) for b in get_active_buyers())

def own_exists(kind: str, offshore: bool) -> bool:
    return any(f["kind"] == kind and f["offshore"] == offshore for f in localdata.own_firms)

def own_found(kind: str, offshore: bool) -> str:
    '''Returns "" on success, else the reason why not.'''
    if kind not in tf.KINDS:
        return "UNKNOWN FIRM TYPE"
    if offshore and not own_offshore_available():
        return "NO OFFSHORE CONTACTS YET"
    if own_exists(kind, offshore):
        return "YOU ALREADY RUN THIS FIRM THERE"
    fee, cap = own_found_cost(kind, offshore)
    raw = f"BR:{fee + cap}"
    if not check_score_values_price_buyable_rawstr(raw):
        return f"NOT ENOUGH BR (NEED {fee + cap})"
    subtract_from_scores_rawstr(raw)
    name = tf.KINDS[kind][0] + (" OFFSHORE" if offshore else "")
    localdata.own_firms.append({"name": name, "kind": kind, "offshore": offshore, "capital": float(cap), "size": tf.START_SIZE,
                                  "pool": 0.0, "carry": 0.0, "founded": localdata.round_number, "share": tf.OWN_SHARE, "last": "JUST FOUNDED", "out": 0})
    return ""

def own_feed(i: int, amount: int = tf.FEED_STEP) -> str:
    if not 0 <= i < len(localdata.own_firms):
        return "NO FIRM SELECTED"
    f = localdata.own_firms[i]
    t = own_input_type(f)
    room = own_need(f) * tf.POOL_MAX_REPORTS - f["pool"]
    amount = min(amount, int(room))
    if amount <= 0:
        return "THE INPUT STORAGE IS FULL"
    if not check_score_values_price_buyable_rawstr(f"{t}:{amount}"):
        return f"NOT ENOUGH {t}"
    subtract_from_scores_rawstr(f"{t}:{amount}")
    f["pool"] += amount
    return f"FED {amount} {t}"

def own_shutdown(i: int) -> str:
    if not 0 <= i < len(localdata.own_firms):
        return "NO FIRM SELECTED"
    f = localdata.own_firms.pop(i)
    back = int(f["capital"])
    if back > 0:
        add_score_surplus("BR", back, "FIRM SHUT DOWN")
    return f"{f['name']} SHUT DOWN, REMAINING CAPITAL {back} BR CREDITED WITH THE NEXT REPORT"

def own_other_person_demand() -> None:
    '''The firms of the person who is NOT played keep asking for input: their feeders (good firms that person holds shares in) grow too.
    The firms themselves do not tick in the background (no eating, growing or producing).'''
    stash = localdata.rebel_stash or {}
    firms, shares = stash.get("own_firms") or [], stash.get("shares") or {}
    if not firms:
        return
    other_is_rebel = not localdata.rebel_active   # the stash holds the person who is not played
    feeders = [b for b in get_active_buyers() if b >= 2 and str(b) not in localdata.firms_taken and (other_is_rebel or int(shares.get(str(b), 0)) > 0)]
    for f in firms:
        for b in feeders:
            grow_buyer(b, tf.EXTERNAL_SHARE * own_need(f) * tf.FEEDER_GROW)

def own_tick() -> None:
    '''Once per report: the firms eat their input, grow or shrink and produce.'''
    own_other_person_demand()
    for f in localdata.own_firms:
        need = own_need(f)
        feeders = own_external_firms(f)
        ext = len(feeders) * tf.EXTERNAL_SHARE * need
        for b in feeders:   # the extra demand and trade makes the feeding firm grow
            grow_buyer(b, tf.EXTERNAL_SHARE * need * tf.FEEDER_GROW)
        from_pool = min(f["pool"], max(0.0, need - ext))
        f["pool"] -= from_pool
        fed = min(need, ext + from_pool)
        short = need - fed
        from_cap = min(f["capital"], short)
        f["capital"] -= from_cap
        coverage = (fed + from_cap) / need if need > 0 else 0.0
        real = fed / need if need > 0 else 0.0
        if real >= 0.999:
            f["size"] = min(own_max_size(f), f["size"] * (1 + tf.GROW))
            f["last"] = "FED, GROWING"
        elif coverage >= 0.999:
            f["last"] = "RUNNING ON CAPITAL"
        else:
            f["size"] = max(tf.MIN_SIZE, f["size"] * (1 - tf.DECAY * (1 - coverage)))
            f["last"] = "STARVING, SHRINKING" if f["size"] > tf.MIN_SIZE else "IDLE, SHUT IT DOWN"
        rate = tf.PROD_RATE * (tf.OFFSHORE_PROD_MULT if f["offshore"] else 1.0)
        out = f["size"] * rate * coverage * f["share"] / 100 + f["carry"]
        if f["size"] <= tf.MIN_SIZE and coverage < 0.001:
            out = f["carry"] = 0.0
        f["carry"] = out - int(out)
        if int(out) > 0:
            add_score_surplus(f["kind"], int(out), f["name"])
        f["out"] = int(out)
