from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import unlocking_types, cosmetic_slots, cosmetics, weapons, weapon_attachements, weapon_attachement_types, weapon_supported_attachements as sup
from utils import weapon_list

# The player enters which weapon he carries in each slot and which attachements it wears, so the game remembers it.
# Stored per character (localdata.loadout: slot name -> [weapon id, [attachement ids]]) and shown again at the next switch.

SLOTS = ["PRIMARY", "SECONDARY", "SIDEARM"]
MAX_LIST = 20

next_id = "RMU_MENUE"   # set by the caller
state = "slots"         # slots -> weapon (search + pick) -> attach (pick attachements)
slot = 0
search = ""

def has_backpack() -> bool:
    '''A backpack cosmetic unlocks the second main weapon slot (without it only one main weapon fits).'''
    rows = functions.get_unlockings_filter(unlocking_types.COSMETIC)
    R = localdata.UNLOCKINGS_R_LENGTH
    value = cosmetics.BACKPACK_NONE
    for i in range(0, len(rows), R):
        if rows[i+localdata.UNLOCKINGS_C_SLOT_ID] == cosmetic_slots.BACKPACK:
            value = rows[i+localdata.UNLOCKINGS_C_VALUE_ID]
    return value != cosmetics.BACKPACK_NONE

def slot_open(i: int) -> bool:
    return SLOTS[i] != "SECONDARY" or has_backpack()

def start(after: str) -> str:
    '''Opens the page; after the player is done it continues with the page id `after`.'''
    global next_id, state, search
    next_id, state, search = after, "slots", ""
    return "RMU_LOADOUT"

def loadout_text(indent: str = "", data: dict = None) -> str:
    '''Weapons and attachements the current character has registered (also used by the switch and update pages).'''
    s = ""
    data = localdata.loadout if data is None else data
    for i, name in enumerate(SLOTS):
        e = data.get(name)
        if not slot_open(i):
            s += f"{indent}{name}: LOCKED (NEEDS A BACKPACK)\n"
            continue
        if not e:
            s += f"{indent}{name}: -\n"
            continue
        att = ", ".join(weapon_attachements.data[a*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME].upper() for a in e[1]) or "NO ATTACHEMENTS"
        s += f"{indent}{name}: {weapon_list.get_name(e[0]).upper()} ({att})\n"
    return s

def supported_attachements(wp_id: int) -> list:
    '''Attachement ids the weapon can carry, grouped by type, without duplicates.'''
    ids = []
    for i in functions.data_iterate_index(sup.data, sup.R_LENGTH):
        if sup.data[i+sup.C_WEAPON_ID] == wp_id and sup.data[i+sup.C_ATTACHEMENT_ID] not in ids:
            ids.append(sup.data[i+sup.C_ATTACHEMENT_ID])
    ids.sort(key=lambda a: (weapon_attachements.data[a*weapon_attachements.R_LENGTH+weapon_attachements.C_TYPE], a))
    return ids

def matching_weapons() -> list:
    n = weapons.data.__len__() // weapons.R_LENGTH
    return [w for w in range(n) if weapon_list.matches_search(w, search)][:MAX_LIST]

def att_type(a: int) -> int:
    return weapon_attachements.data[a*weapon_attachements.R_LENGTH+weapon_attachements.C_TYPE]

class DefInputHandler(InputHandler):
    takes_empty_input = True   # empty Enter clears the search
    def handleCharInput(self, result: UserInputResult):
        global state, search
        self.next_prompt_id = "RMU_LOADOUT"
        if result.result == "c":
            if state == "slots":
                functions.save_localdata_to_file()
                self.next_prompt_id = next_id
            else:
                state, search = "slots", ""
        elif result.result == "x" and state == "slots":
            localdata.loadout = {}
        elif result.result == "x" and state == "weapon":
            localdata.loadout.pop(SLOTS[slot], None)
            state, search = "slots", ""

    def handleOptionInput(self, result: UserInputResult):
        global state, slot, search
        n = result.result
        if state == "slots":
            if 0 <= n < len(SLOTS) and slot_open(n):
                slot, search, state = n, "", "weapon"
        elif state == "weapon":
            if n in matching_weapons():
                localdata.loadout[SLOTS[slot]] = [n, []]
                state = "attach"
        elif state == "attach":
            e = localdata.loadout.get(SLOTS[slot])
            options = supported_attachements(e[0]) if e else []
            if e and 0 <= n < len(options):
                a = options[n]
                if a in e[1]:
                    e[1].remove(a)
                else:
                    # one attachement per type (muzzle, scope, ...)
                    e[1][:] = [x for x in e[1] if att_type(x) != att_type(a)] + [a]
        self.next_prompt_id = "RMU_LOADOUT"

    def handleStringInput(self, result: UserInputResult):
        global search
        if state == "weapon":
            search = result.result
        self.next_prompt_id = "RMU_LOADOUT"

    def on_next_prompt_id_changed(self):
        pass

def body() -> str:
    if state == "slots":
        s = "".join(f"[{i}] {line}" for i, line in enumerate(loadout_text().splitlines(keepends=True)))
        return (f"{s}-----------------------------\n"
                "TYPE IN NUMBER TO ENTER THE WEAPON OF A SLOT\n"
                "[x]: CLEAR ALL SLOTS\n[c]: CONTINUE")
    if state == "weapon":
        lines = "".join(f"[{w}] {weapon_list.get_type_name(w):<4} {weapon_list.get_name(w)}\n" for w in matching_weapons())
        return (f"SLOT {SLOTS[slot]}: WHICH WEAPON DO YOU CARRY?\n-----------------------------\n"
                f"{lines or 'NO WEAPON MATCHES THE SEARCH' + chr(10)}"
                "-----------------------------\n"
                f"TYPE TEXT TO SEARCH (NAME OR TYPE): {weapon_list.search_field_str(search)}\n"
                "TYPE IN NUMBER TO SELECT WEAPON\n[x]: SLOT IS EMPTY\n[c]: BACK")
    e = localdata.loadout.get(SLOTS[slot])
    s = ""
    for i, a in enumerate(supported_attachements(e[0]) if e else []):
        mark = "X" if a in e[1] else " "
        tname = weapon_attachement_types.data[att_type(a)*weapon_attachement_types.R_LENGTH+weapon_attachement_types.C_NAME]
        s += f"[{i:>2}] [{mark}] {tname.upper():<12} {weapon_attachements.data[a*weapon_attachements.R_LENGTH+weapon_attachements.C_NAME].upper()}\n"
    return (f"SLOT {SLOTS[slot]}: {weapon_list.get_name(e[0]).upper() if e else '-'}\nWHICH ATTACHEMENTS DOES IT WEAR?\n"
            "-----------------------------\n"
            f"{s or 'NO ATTACHEMENTS AVAILABLE' + chr(10)}"
            "-----------------------------\n"
            "TYPE IN NUMBER TO SET / REMOVE AN ATTACHEMENT (ONE PER TYPE)\n[c]: DONE")

#mandatory
msg = [
    lambda:
        "ENTER YOUR EQUIPMENT\n"
        "(WEAPONS AND ATTACHEMENTS YOU CARRY RIGHT NOW)\n"
        "-----------------------------\n"
        f"{body()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("c"), userInput.CharCondition("x"), userInput.StringCondition()]}
