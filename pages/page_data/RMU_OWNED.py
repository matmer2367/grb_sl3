from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import unlocking_conditions, unlocking_types, cosmetic_slots, cosmetics, weapons
from gamedata import unlockings_scoretable_base as usb
from utils import weapon_list

current_search_text = ""
current_group = None   # None = category overview
_items = None   # [(kind, key, group, name)]  kind 'w' = weapon (key = weapon id), 'c' = cosmetic (key = slot*10000+value)

def _no_clothing_color(slot_id: int) -> bool:
    return cosmetic_slots.data[slot_id*cosmetic_slots.R_LENGTH+cosmetic_slots.C_COSMETIC_TYPE] in (1, 2)

def get_items() -> list:
    '''All weapons and all cosmetics the tool can demand (colors, body looks and forced team patches are not part of it).'''
    global _items
    if _items is not None:
        return _items
    items = []
    for wid in range(weapons.data.__len__() // weapons.R_LENGTH):
        items.append(("w", wid, weapon_list.get_type_name(wid), weapon_list.get_name(wid)))
    d, R = usb.data, usb.R_LENGTH
    seen = set()
    for i in range(d.__len__() // R):
        if d[i*R+usb.C_UNLOCKING_TYPE] != unlocking_types.COSMETIC or d[i*R+usb.C_UNLOCKING_CONDITION_ID] == 0:
            continue   # base rows are the defaults every player has
        slot, value = d[i*R+usb.C_SLOT_ID], d[i*R+usb.C_VALUE_ID]
        if slot == cosmetic_slots.PATCHES or not _no_clothing_color(slot) or (slot, value) in seen:
            continue
        seen.add((slot, value))
        items.append(("c", slot*functions.COSMETIC_KEY_FACTOR+value,
                      cosmetic_slots.data[slot*cosmetic_slots.R_LENGTH+cosmetic_slots.C_NAME].upper(),
                      cosmetics.data[value*cosmetics.R_LENGTH+cosmetics.C_NAME]))
    for cid in range(len(localdata_conditions_range())):
        if unlocking_conditions.is_story_gated(cid):
            items.append(("u", cid, "STORY / FEATURES", condition_label(cid)))
    _items = items
    return items

def localdata_conditions_range():
    return range(unlocking_conditions.data.__len__() // unlocking_conditions.R_LENGTH)

def condition_label(cid: int) -> str:
    '''Readable name of a condition id (from the constant names; upgrade blocks are numbered).'''
    uc = unlocking_conditions
    for prefix in ("POLICE_SCOUT", "REBELLION_ASSAULT", "SCOUT_ENGINEERS", "TEAM_ECHELON", "ECHELON_COUNTERMEASURE", "GOVERNMENT_AGENCY"):
        start, ln = getattr(uc, prefix+"_UPGRADES_I_START"), getattr(uc, prefix+"_UPGRADES_LEN")
        if start <= cid < start+ln:
            return f"{prefix.replace('_', ' | ', 1).replace('_', ' ')} UPGRADE {cid-start+1}"
    for name, val in vars(uc).items():
        if name.isupper() and type(val) is int and val == cid and not name.endswith(("_LEN", "_MIN")) and "START" not in name:
            return name.replace("NT_", "").replace("_", " ")
    return f"CONDITION {cid}"

# what a beginner should have unlocked in the game so the tool is playable (weapon ids / cosmetic keys)
# only the handgun is mandatory in GBR (primary / secondary may stay empty)
STARTER_WEAPONS = [weapons.HDG_P227_SURVIVAL]
STARTER_COSMETICS = ["survivor bandana", "civilian work gloves", "cargo pants", "fixits shirt", "fixits pack"]

def get_starter_items() -> list:
    return [it for it in get_items()
            if (it[0] == "w" and it[1] in STARTER_WEAPONS) or (it[0] == "c" and it[3].lower() in STARTER_COSMETICS)]

def get_starter_hint_str(always: bool = False) -> str:
    '''Hint block for beginners: the items they should unlock in the game first (hidden once they are all marked).'''
    missing = [it for it in get_starter_items() if not is_owned(it)]
    if not missing and not always:
        return ""
    names = ", ".join(it[3] for it in get_starter_items())
    return ("BEGINNER TIP: UNLOCK THESE IN THE GAME FIRST, THE TOOL CANNOT WORK WITHOUT THEM:\n"
            f"{names}\n"
            "A HANDGUN MUST ALWAYS BE EQUIPPED IN GBR. PRIMARY / SECONDARY ARE OPTIONAL.\n")

def is_owned(item) -> bool:
    kind, key = item[0], item[1]
    if kind == "u":
        return key not in localdata.locked_conditions
    return (key not in localdata.not_owned_weapons) if kind == "w" else (key not in localdata.not_owned_cosmetics)

def set_owned(item, owned: bool) -> None:
    lst = {"w": localdata.not_owned_weapons, "c": localdata.not_owned_cosmetics, "u": localdata.locked_conditions}[item[0]]
    if owned and item[1] in lst:
        lst.remove(item[1])
    elif not owned and item[1] not in lst:
        lst.append(item[1])

def visible() -> list:
    '''(number, item) of the items matching the search; the number is the index in the full list.'''
    needle = current_search_text.lower()
    return [(n, it) for n, it in enumerate(get_items())
            if (current_group is None or it[2] == current_group)
            and (needle == "" or needle in it[3].lower() or needle in it[2].lower())]

def get_groups() -> list:
    out = []
    for it in get_items():
        if it[2] not in out:
            out.append(it[2])
    return out

def in_list_view() -> bool:
    return current_group is not None or current_search_text != ""

def get_overview_str() -> str:
    out = ""
    for i, g in enumerate(get_groups()):
        its = [it for it in get_items() if it[2] == g]
        out += f"[{i:>2}] {g:<22} {sum(is_owned(x) for x in its):>3}/{len(its)}\n"
    return out

def apply_changes() -> None:
    pending = list(localdata.changed_unlockings)   # ownership changes are the player's own, not news
    functions.unblock_unlockings()
    localdata.changed_unlockings[:] = pending
    functions.save_localdata_to_file()

def get_list_str() -> str:
    out = ""
    group = None
    for n, it in visible():
        if it[2] != group:
            group = it[2]
            out += f"-- {group} --\n"
        mark = f"{bcolors.GREEN}[x]{bcolors.ENDC}" if is_owned(it) else "[ ]"
        out += f"{mark} {n:>3}  {it[3]}\n"
    return out or "NOTHING MATCHES THE SEARCH\n"

def get_count_str() -> str:
    items = get_items()
    w = [i for i in items if i[0] == "w"]
    c = [i for i in items if i[0] == "c"]
    u = [i for i in items if i[0] == "u"]
    return (f"WEAPONS OWNED: {sum(is_owned(i) for i in w)}/{len(w)}   "
            f"COSMETICS OWNED: {sum(is_owned(i) for i in c)}/{len(c)}   "
            f"FEATURES REACHED: {sum(is_owned(i) for i in u)}/{len(u)}")

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global current_group, current_search_text
        if result.result == "q":
            if in_list_view():
                current_group = None
                current_search_text = ""
                self.next_prompt_id = "RMU_OWNED"
            else:
                self.next_prompt_id = "RMU_MENUE"
            return
        if result.result in ("a", "n") and in_list_view():
            for _, it in visible():
                set_owned(it, result.result == "a")
            apply_changes()
        self.next_prompt_id = "RMU_OWNED"

    def handleOptionInput(self, result: UserInputResult):
        global current_group
        items = get_items()
        n = result.result
        if not in_list_view():
            groups = get_groups()
            if 0 <= n < len(groups):
                current_group = groups[n]
        elif 0 <= n < len(items) and (current_group is None or items[n][2] == current_group):
            set_owned(items[n], not is_owned(items[n]))
            apply_changes()
        self.next_prompt_id = "RMU_OWNED"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text, current_group
        text = result.result.strip()
        if text == "" and current_search_text == "":
            current_group = None  # Enter on an empty search leaves the category
        current_search_text = text
        self.next_prompt_id = "RMU_OWNED"

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "OWNED ITEMS CHECKLIST\n"
        "MARK WHAT YOU HAVE ALREADY UNLOCKED IN THE GAME [x].\n"
        "THE TOOL ONLY DEMANDS OR ROLLS ITEMS YOU OWN.\n"
        "STORY / FEATURES: MARK ONLY WHAT YOU HAVE REACHED IN THE GAME (DRONE, OPT CAMO, TEAMS, UPGRADES...).\n"
        "NEW SAVE = NOTHING MARKED: UNLOCK WEAPONS IN THE GAME FIRST, THEN MARK THEM HERE.\n"
        f"{get_starter_hint_str()}"
        "----------------------------------------------\n"
        f"{get_list_str() if in_list_view() else get_overview_str()}"
        "----------------------------------------------\n"
        f"{get_count_str()}\n"
        f"{'TYPE IN NUMBER TO TOGGLE AN ITEM, Q GOES BACK:' if in_list_view() else 'TYPE IN NUMBER TO OPEN A CATEGORY:'}\n"
        "TYPE TEXT TO SEARCH (NAME OR GROUP, ENTER CLEARS):\n"
        f"{weapon_list.search_field_str(current_search_text)}\n"
        "TYPE A TO MARK ALL SHOWN ITEMS AS OWNED, N TO MARK THEM AS NOT OWNED\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
        console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
        console_prompt.PromptKeyOption(20, "A", "ALL OWNED"),
        console_prompt.PromptKeyOption(21, "N", "NONE OWNED"),
        console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
        console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("a"), userInput.CharCondition("n"), userInput.StringCondition()]}
