import yaml
from data import weapon_attachement_types, weapon_attachements, weapon_types, weapon_upgrade_types, weapons
import localdata

def data_iterate_index(data: list, r_len: int):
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

def data_find(data: list, r_len: int, column_c: int, search_value: any, start_val: int = 0) -> int:
    '''
    Returns the first found index from data (-> i*r_len).
    Search starts at index of start_val (i).
    Returns -1 if nothing found
    '''

    for i in range((data.__len__()//r_len)-start_val):
        if data[(i+start_val)*r_len+column_c] == search_value:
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

def update_wac_index_register():
    localdata.wac_index_register.clear()
    d = localdata.weapon_attachements_config
    count = 0
    for v in data_iterate_set(d, localdata.WAC_R_LENGTH):
        key = localdata.wac_to_key(v[localdata.WAC_C_WEAPON_TYPE_ID], v[localdata.WAC_C_WEAPON_ID], v[localdata.WAC_C_ATTACHEMENT_TYPE_ID], v[localdata.WAC_C_ATTACHEMENT_ID])
        localdata.wac_index_register[key] = count
        count += 1

def set_wac_row(wpt_id: int, wp_id: int, att_id: int, at_id: int, ut_id: int, ulvl_to_reach: int, u_order_num: int):
    key = localdata.wac_to_key(wpt_id, wp_id, att_id, at_id)
    idx = localdata.wac_index_register.get(key)
    if idx == None:
        localdata.weapon_attachements_config.append(wpt_id)
        localdata.weapon_attachements_config.append(wp_id)
        localdata.weapon_attachements_config.append(att_id)
        localdata.weapon_attachements_config.append(at_id)
        localdata.weapon_attachements_config.append(ut_id)
        localdata.weapon_attachements_config.append(ulvl_to_reach)
        localdata.weapon_attachements_config.append(u_order_num)
        update_wac_index_register()
    else:
        localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_TYPE_ID] = ut_id
        localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_LVL_TO_REACH] = ulvl_to_reach
        localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_ORDER_NUM] = u_order_num

def get_wac_row(wpt_id: int, wp_id: int, att_id: int, at_id: int) -> tuple:
    key = localdata.wac_to_key(wpt_id, wp_id, att_id, at_id)
    idx = localdata.wac_index_register.get(key)
    if idx == None:
        return -1, -1, -1
    else:
        return localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_TYPE_ID], localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_LVL_TO_REACH], localdata.weapon_attachements_config[idx*localdata.WAC_R_LENGTH+localdata.WAC_C_UPGRADE_ORDER_NUM]

def get_available_attachements_amount_of_type(att_type: int) -> int:
    filtered_list = data_filter(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, att_type)
    return filtered_list.__len__()//weapon_attachements.R_LENGTH

def save_localdata_to_file():
    clean_dump_list = []
    for v in data_iterate_set(localdata.weapon_attachements_config, localdata.WAC_R_LENGTH):
        if v[localdata.WAC_C_UPGRADE_TYPE_ID] == -1 or v[localdata.WAC_C_UPGRADE_LVL_TO_REACH] == -1 or v[localdata.WAC_C_UPGRADE_ORDER_NUM] == -1:
            continue
        clean_dump_list.append(f"{v[localdata.WAC_C_WEAPON_TYPE_ID]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_WEAPON_ID]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_ATTACHEMENT_TYPE_ID]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_ATTACHEMENT_ID]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_UPGRADE_TYPE_ID]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_UPGRADE_LVL_TO_REACH]}\n")
        clean_dump_list.append(f"{v[localdata.WAC_C_UPGRADE_ORDER_NUM]}\n")
        
    with open("save_data.data", "w") as f:
        f.writelines(clean_dump_list)

def load_localdata_from_file():
    with open("save_data.data", "r") as f:
        for line in f.readlines():
            localdata.weapon_attachements_config.append(int(line))

def generate_txt_data_list() -> str:
    lines = []

    sorted_sets = []
    for v in data_iterate_set(localdata.weapon_attachements_config, localdata.WAC_R_LENGTH):
        n_set = []
        n_set.append(v[localdata.WAC_C_WEAPON_TYPE_ID])
        n_set.append(v[localdata.WAC_C_WEAPON_ID])
        n_set.append(v[localdata.WAC_C_ATTACHEMENT_TYPE_ID])
        n_set.append(v[localdata.WAC_C_ATTACHEMENT_ID])
        n_set.append(v[localdata.WAC_C_UPGRADE_TYPE_ID])
        n_set.append(v[localdata.WAC_C_UPGRADE_LVL_TO_REACH])
        n_set.append(v[localdata.WAC_C_UPGRADE_ORDER_NUM])
        sorted_sets.append(n_set)

    sorted_sets.sort(key=lambda v: v[localdata.WAC_C_WEAPON_TYPE_ID]*1_000_000_000_000_000+v[localdata.WAC_C_WEAPON_ID]*1_000_000_000_000+v[localdata.WAC_C_UPGRADE_TYPE_ID]*1_000_000_000+v[localdata.WAC_C_UPGRADE_LVL_TO_REACH]*1_000_000+v[localdata.WAC_C_UPGRADE_ORDER_NUM])

    last_weapon_id = -1
    last_upgrade_type_id = -1
    for v in sorted_sets:
        weapon_type_name_upper = f"{weapon_types.data[v[localdata.WAC_C_WEAPON_TYPE_ID]*weapon_types.R_LENGTH+weapon_types.C_NAME]}".upper().replace("-"," ").replace(" ", "_")
        weapon_name_upper = f"{weapons.data[v[localdata.WAC_C_WEAPON_ID]*weapons.R_LENGTH+weapons.C_NAME]}".upper().replace("-"," ").replace(" ", "_")
        weapon_attachement_type_name_upper = f"{weapon_attachement_types.data[v[localdata.WAC_C_ATTACHEMENT_TYPE_ID]*weapon_attachement_types.R_LENGTH+weapon_attachement_types.C_NAME]}".upper().replace("-"," ").replace(" ", "_")
        weapon_attachement_type_suffix_attachement = weapon_attachement_type_name_upper
        weapon_attachement_name_upper = f"{weapon_attachements.data[v[localdata.WAC_C_ATTACHEMENT_ID]*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME]}".upper().replace("-"," ").replace(" ", "_")
        if v[localdata.WAC_C_ATTACHEMENT_TYPE_ID] in [weapon_attachement_types.MAGAZINES, weapon_attachement_types.UNDERBARRELS, weapon_attachement_types.MUZZLES]:
            weapon_attachement_type_suffix_attachement = weapon_attachement_type_name_upper.removesuffix("S")
        weapon_upgrade_type_name_upper = f"{weapon_upgrade_types.data[v[localdata.WAC_C_UPGRADE_TYPE_ID]*weapon_upgrade_types.R_LENGTH+weapon_upgrade_types.C_NAME]}".upper().replace("-"," ").replace(" ", "_")
        upgrade_lvl = v[localdata.WAC_C_UPGRADE_LVL_TO_REACH]
        order_num = v[localdata.WAC_C_UPGRADE_ORDER_NUM]
        if v[localdata.WAC_C_UPGRADE_TYPE_ID] != last_upgrade_type_id:
            lines.append("\n")
        elif v[localdata.WAC_C_WEAPON_ID] != last_weapon_id:
            lines.append("\n\n")
        lines.append(f"weapon_types.{weapon_type_name_upper}, weapons.{weapon_type_name_upper}_{weapon_name_upper}, weapon_attachement_types.{weapon_attachement_type_name_upper}, weapon_attachements.{weapon_attachement_type_suffix_attachement}_{weapon_attachement_name_upper}, weapon_upgrade_types.{weapon_upgrade_type_name_upper}, {upgrade_lvl}, {order_num},\n")
        last_upgrade_type_id = v[localdata.WAC_C_UPGRADE_TYPE_ID]
        last_weapon_id = v[localdata.WAC_C_WEAPON_ID]


    with open("out.txt", "w") as f:
        f.writelines(lines)