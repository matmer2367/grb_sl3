from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from gamedata import unlocking_conditions as uc, unlockings_scoretable_base as ub, unlocking_types as T
from gamedata import items, cosmetic_slots, cosmetics, weapons, settings, setting_states as SS
from utils import text_list

# Sections of this page. Each entry: (feature, condition id, requirement as text).
# The requirement texts are written from gamedata/unlocking_conditions.py (the lambdas can not be read back).
# The UNLOCKS column is generated from gamedata/unlockings_scoretable_base.py.
SECTIONS = [
    ("KEYS & HUD", [
        ("grab enemies, close combat", uc.CQC_BR, "BR >= 100 and BR/CV >= 1/6 (CV = 0 is ok)"),
        ("close combat (squad phase)", uc.SQUAD_CLOSE_COMBAT_UNLOCK, "BR >= 100"),
        ("grab enemies (squad phase)", uc.SQUAD_GRAB_ENEMIES_UNLOCK, "BR >= 100"),
        ("close combat (rebel)", uc.REBEL_CLOSE_COMBAT_UNLOCK, "playing the rebel civilian"),
        ("grab enemies (rebel)", uc.REBEL_GRAB_ENEMIES_UNLOCK, "playing the rebel civilian"),
        ("use nightvision", uc.NT_NIGHTVISION_UNLOCK, "TCH >= 500 and TCH/CV > 1/5"),
        ("use optical camouflage", uc.NT_OPT_CAMO_UNLOCK, "TCH >= 15000 and TCH/CV >= 2/5"),
        ("use drone", uc.NT_DRONE_UNLOCK, "TCH > 150 and TCH/CV >= 1/20"),
        ("switch muzzle (while aiming)", uc.MUZZLE_SWITCH_UNLOCK,
         "team Echelon | Countermeasure active and BR >= 100 and BR/CV >= 1/6 and CNTR >= 2500"),
        ("minimap detection cloud", uc.TECH_ENGINEERS_CLOUD_UNLOCK,
         "team Rebellion | Engineers active and TCH >= 7500 and TCH/CV >= 49/20 and AS > 0"),
        ("minimap", uc.NT_MINIMAP_UNLOCK, "TCH >= 500 and TCH/CV >= 3/5"),
        ("detection gauge", uc.NT_DETECTION_WARNING_UNLOCK, "TCH >= 150 and TCH/CV >= 6/5"),
        ("ammo loss on reload OFF", uc.AMMO_LOSS_OFF_UNLOCK,
         f"CV >= {uc.AMMO_LOSS_OFF_CV_MIN} and MLK >= {uc.AMMO_LOSS_OFF_MLK_MIN}"),
        ("class technique (base)", uc.NT_AS_C1, "AS >= 20000"),
        ("class technique: Police | Scout", uc.POLICE_SCOUT_BASE, "team Police | Scout active, no score needed"),
        ("class technique: Rebellion | Assault", uc.REBELLION_ASSAULT_UPGRADES_I_START+4,
         "team Rebellion | Assault active and CNTR/CV >= 4/5"),
        ("class technique: Rebellion | Engineers", uc.SCOUT_ENGINEERS_UPGRADES_I_START+1,
         "team Rebellion | Engineers active and TCH/CV >= 9/5"),
        ("class technique: Echelon Agent", uc.TEAM_ECHELON_UPGRADES_I_START+0,
         "team Echelon Agent active and CNTR/CV >= 7/5"),
        ("class technique: Echelon | Countermeasure", uc.ECHELON_COUNTERMEASURE_UPGRADES_I_START+2,
         "team Echelon | Countermeasure active and TCH/CV >= 4/5"),
    ]),
    ("ITEMS", [
        ("Breach torch", uc.NT_IBP_CNTR_1, "CNTR >= 5000"),
        ("Rocket launcher", uc.NT_IBP_CNTR_2, "CNTR >= 15000"),
        ("Syringe mk.1", uc.NT_H_MED_1, "MED >= 2000"),
        ("Emp grenade mk.1", uc.SCOUT_ENGINEERS_UPGRADES_I_START+0, "team Rebellion | Engineers active and TCH >= 1500"),
    ]),
    ("COSMETICS", [
        ("BR tier 0", uc.BR_0, "BR >= 10 and BR/CV >= 1/6"),
        ("BR tier 1", uc.BR_1, "BR >= 30 and BR/CV >= 1/2"),
        ("BR tier 2", uc.BR_2, "BR >= 50 and BR/CV >= 1"),
        ("BR tier 3", uc.BR_3, "BR >= 70 and BR/CV >= 5/2"),
        ("BR tier 4", uc.BR_4, "BR >= 100 and BR/CV >= 16/5"),
        ("cloth tier 1", uc.NT_CL_T1, "CL >= 500"),
        ("cloth tier 2", uc.NT_CL_T2, "CL >= 1500"),
        ("cloth vest", uc.NT_CL_V1, "CL >= 2000"),
        ("cloth pants", uc.NT_CL_P1, "CL >= 800"),
    ]),
    ("TEAM PERKS", [
        ("Rebellion | Assault: cosmetic", uc.REBELLION_ASSAULT_UPGRADES_I_START+0,
         "team Rebellion | Assault active and CNTR >= 500"),
        ("Rebellion | Assault: main weapon slots", uc.REBELLION_ASSAULT_UPGRADES_I_START+1,
         "team Rebellion | Assault active and CNTR >= 2500"),
        ("Rebellion | Assault: weapon SVD-63", uc.REBELLION_ASSAULT_UPGRADES_I_START+2,
         "team Rebellion | Assault active and CNTR >= 2500"),
        ("Rebellion | Assault: bandages", uc.REBELLION_ASSAULT_UPGRADES_I_START+3,
         "team Rebellion | Assault active and CL >= 350"),
        ("Echelon | Countermeasure: cosmetic", uc.ECHELON_COUNTERMEASURE_UPGRADES_I_START+0,
         "team Echelon | Countermeasure active and CL >= 3500"),
        ("Echelon | Countermeasure: cosmetic 2", uc.ECHELON_COUNTERMEASURE_UPGRADES_I_START+1,
         "team Echelon | Countermeasure active and CL >= 4500"),
    ]),
]

SHOWN_SCORES = ["AS", "BR", "CV", "CNTR", "TCH", "MED", "CL"]

# currently shown section index, set by the digit keys
current_section = 0

SETSTATE_NAMES = {getattr(SS, n): n.replace("SETSTATE_", "").lower().replace("_", " ")
                  for n in dir(SS) if n.startswith("SETSTATE_") and isinstance(getattr(SS, n), int)}
TYPE_NAMES = {getattr(T, n): n.lower().replace("_", " ")
              for n in dir(T) if n.isupper() and isinstance(getattr(T, n), int) and not n.startswith(("C_", "R_"))}

def _name(table: list, r_len: int, c_name: int, index: int) -> str:
    return table[index*r_len + c_name]

def _cond_rows(cond_id: int) -> list:
    d = ub.data
    r = ub.R_LENGTH
    return [d[i*r:i*r+r] for i in range(d.__len__() // r) if d[i*r+ub.C_UNLOCKING_CONDITION_ID] == cond_id]

# settings that belong to the class technique (the team base unlock also gives gear, weapons, items, ...)
CLASS_TECHNIQUE_SETTINGS = [settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, settings.SETTING_CLASS_TECHNIQUE]

def describe_unlocks(cond_id: int, only_settings: list = None) -> str:
    '''
    Translates the rows of one condition into readable text, e.g. "use drone = key user specified".
    only_settings: if given, only these setting rows are shown (all other rows are left out).
    '''
    parts = []
    for row in _cond_rows(cond_id):
        t = row[ub.C_UNLOCKING_TYPE]
        slot = row[ub.C_SLOT_ID]
        value = row[ub.C_VALUE_ID]
        if only_settings is not None and not (t == T.SETTING and slot in only_settings):
            continue
        if t == T.ITEM_BUY_PERMISSION:
            parts.append("buy " + _name(items.data, items.R_LENGTH, items.C_NAME, slot))
        elif t == T.COSMETIC:
            parts.append(_name(cosmetic_slots.data, cosmetic_slots.R_LENGTH, cosmetic_slots.C_NAME, slot)
                         + " = " + _name(cosmetics.data, cosmetics.R_LENGTH, cosmetics.C_NAME, value))
        elif t in (T.COSMETIC_RANDOM_PERMA, T.COSMETIC_RANDOM_PER_UNLOCK):
            parts.append(_name(cosmetic_slots.data, cosmetic_slots.R_LENGTH, cosmetic_slots.C_NAME, slot) + " = random")
        elif t == T.WEAPON_BUY_PERMISSION:
            parts.append("buy weapon " + _name(weapons.data, weapons.R_LENGTH, weapons.C_NAME, slot))
        elif t == T.WEAPON_USAGE_PERMISSION:
            parts.append("use weapon " + _name(weapons.data, weapons.R_LENGTH, weapons.C_NAME, slot))
        elif t == T.SETTING:
            parts.append(_name(settings.data, settings.R_LENGTH, settings.C_TITLE, slot)
                         + " = " + SETSTATE_NAMES.get(value, str(value)))
        else:
            parts.append(TYPE_NAMES.get(t, str(t)))
    return "; ".join(parts) if parts else "-"

def build_section_text(index: int) -> str:
    title, entries = SECTIONS[index]
    rows = []
    for feature, cond_id, requirement in entries:
        only = CLASS_TECHNIQUE_SETTINGS if feature.startswith("class technique") else None
        rows.append([feature, requirement, describe_unlocks(cond_id, only)])
    return text_list.format_table(["FEATURE", "REQUIREMENT", "UNLOCKS"], rows, [20, 28, 28], title=title)

def build_unlocks_text() -> str:
    values = "  ".join(f"{code}:{functions.get_score_value(code)}" for code in SHOWN_SCORES)
    index = current_section if current_section < len(SECTIONS) else 0
    return f"CURRENT SCORES: {values}\n\n" + build_section_text(index)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global current_section
        if result.result == "q":
            current_section = 0
            self.next_prompt_id = "RMU_TIPPS"

    def handleOptionInput(self, result: UserInputResult):
        global current_section
        current_section = result.result
        self.next_prompt_id = "RMU_TIPPS_UNLOCKS"

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda: build_unlocks_text()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[console_prompt.PromptNumeratedOption(f"[{title}]") for title, _ in SECTIONS],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, len(SECTIONS)-1)]}
