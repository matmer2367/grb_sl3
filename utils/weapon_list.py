from gamedata import weapon_types, weapons

def get_type_name(wp_id: int) -> str:
    '''Weapon type in upper case, e.g. HDG, ASR.'''
    return weapon_types.data[weapons.data[wp_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]].upper()

def get_name(wp_id: int) -> str:
    return weapons.data[wp_id*weapons.R_LENGTH+weapons.C_NAME]

def matches_search(wp_id: int, search_text: str) -> bool:
    '''Empty search matches everything. Otherwise the text is searched in the weapon name and the weapon type.'''
    if search_text == "":
        return True
    needle = search_text.lower()
    return needle in get_name(wp_id).lower() or needle in weapon_types.data[weapons.data[wp_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]].lower()

def search_field_str(search_text: str) -> str:
    '''Shows the active search text inside the input field, or the dotted placeholder.'''
    return search_text if search_text != "" else ".............."
