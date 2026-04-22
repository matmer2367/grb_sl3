import localdata
import random
from gamedata import scoretypes, unlocking_conditions, unlocking_types, unlocking_types_conversion_at_load, cosmetic_random_sets, unlockings_scoretable_base

def load_score() -> None:
    d = scoretypes.data
    dscore = localdata.score
    rlen = scoretypes.R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        dscore.append(d[i*rlen+scoretypes.C_CODE])  #C_CODE
        dscore.append(0)                            #NUM_VALUE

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
        
def add_score(type: str, num: int) -> None:
    d = localdata.score
    rlen = localdata.SCORE_R_LENGTH
    size = d.__len__() // rlen
    for i in range(size):
        if d[i*rlen+localdata.SCORE_C_TYPE_CODE] == type:
            d[i*rlen+localdata.SCORE_C_NUM_VALUE] += num
            return

def get_score_values_typesRawStr(types: str) -> list:
    res = []
    types = types.split(",")
    for type in types:
        score_type_val = get_score_value(type)
        if score_type_val is not None:
            res.append(score_type_val)
    return res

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
    lambda_fullfilled = lambda_func(*get_score_values_typesRawStr(req_scoretypes_str)) if req_scoretypes_str is not None else True
    if unlock_index == None:
        return team_fullfilled and lambda_fullfilled
    else:
        return team_fullfilled and lambda_fullfilled and localdata.unlockings[unlock_index+localdata.UNLOCKING_C_ORDER_NUM] < order_num

# clear unblocks array before executing, for enabling downgrading
def unblock_unlockings():
    usbd = localdata.unlocking_scoretable
    udbrlen = localdata.UNLOCKING_SCORETABLE_R_LENGTH
    udbsize = usbd.__len__() // udbrlen

    for i in range(udbsize):
        unlock_type = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_TYPE]
        cond_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_CONDITION_ID]
        slot_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_SLOT_ID]
        value_id = usbd[i*udbrlen+localdata.UNLOCKING_SCORETABLE_C_VALUE_ID]

        il_id = localdata.unlockings_id_list_get_id(unlock_type, cond_id, slot_id)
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
            localdata.unlockings[unlock_index+localdata.UNLOCKING_C_TYPE] = unlock_type
            localdata.unlockings[unlock_index+localdata.UNLOCKING_C_SLOT_ID] = slot_id
            localdata.unlockings[unlock_index+localdata.UNLOCKING_C_VALUE_ID] = value_id
            localdata.unlockings[unlock_index+localdata.UNLOCKING_C_ORDER_NUM] = unlocking_conditions.data[cond_id*unlocking_conditions.R_LENGTH+unlocking_conditions.C_ORDER_NUM]
            localdata.overwritten_unlockings.append(unlock_type)
            localdata.overwritten_unlockings.append(slot_id)
            localdata.overwritten_unlockings.append(value_id)
            localdata.overwritten_unlockings.append(unlocking_conditions.data[cond_id*unlocking_conditions.R_LENGTH+unlocking_conditions.C_ORDER_NUM])
            
