from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import unlocking_types, cosmetic_slots, cosmetics, weapons
from gamedata import unlockings_scoretable_base as usb
from utils import weapon_list

current_search_text = ""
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
    _items = items
    return items

def is_owned(item) -> bool:
    kind, key = item[0], item[1]
    return (key not in localdata.not_owned_weapons) if kind == "w" else (key not in localdata.not_owned_cosmetics)

def set_owned(item, owned: bool) -> None:
    lst = localdata.not_owned_weapons if item[0] == "w" else localdata.not_owned_cosmetics
    if owned and item[1] in lst:
        lst.remove(item[1])
    elif not owned and item[1] not in lst:
        lst.append(item[1])

def visible() -> list:
    '''(number, item) of the items matching the search; the number is the index in the full list.'''
    needle = current_search_text.lower()
    return [(n, it) for n, it in enumerate(get_items()) if needle == "" or needle in it[3].lower() or needle in it[2].lower()]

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
    return (f"WEAPONS OWNED: {sum(is_owned(i) for i in w)}/{len(w)}   "
            f"COSMETICS OWNED: {sum(is_owned(i) for i in c)}/{len(c)}")

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
            return
        if result.result in ("a", "n"):
            for _, it in visible():
                set_owned(it, result.result == "a")
            apply_changes()
        self.next_prompt_id = "RMU_OWNED"

    def handleOptionInput(self, result: UserInputResult):
        items = get_items()
        n = result.result
        if 0 <= n < len(items):
            set_owned(items[n], not is_owned(items[n]))
            apply_changes()
        self.next_prompt_id = "RMU_OWNED"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_OWNED"

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "OWNED ITEMS CHECKLIST\n"
        "MARK WHAT YOU HAVE ALREADY UNLOCKED IN THE GAME [x].\n"
        "THE TOOL ONLY DEMANDS OR ROLLS ITEMS YOU OWN.\n"
        "----------------------------------------------\n"
        f"{get_list_str()}"
        "----------------------------------------------\n"
        f"{get_count_str()}\n"
        "TYPE IN NUMBER TO TOGGLE AN ITEM:\n"
        "TYPE TEXT TO SEARCH (NAME OR GROUP, EMPTY TEXT CLEARS):\n"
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
