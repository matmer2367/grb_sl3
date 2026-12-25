import pkgutil
from .bcolors import bcolors

# Farbe pro Seite (Titelzeile und Menü-Indizes). Seiten ohne Eintrag bleiben weiß.
PAGE_GROUP_COLORS = {
    bcolors.GREEN: [
        "RMU_PERMITTED_BUY", "RMU_WEAPON_STORE",
        "RMU_JOB_OFFERINGS_MAIN", "RMU_JOB_OFFERINGS_REQUIREMENTS_VIEW", "RMU_JOB_HDG_NOTICE", "RMU_SQUAD_SELECT",
    ],
    bcolors.YELLOW: [
        "RMU_SELL_RESSOURCE_MAIN", "RMU_SELL_SUMMARY",
    ],
    bcolors.CYAN: [
        "RMU_CONFISCATION_OVERVIEW", "RMU_WEAPON_INVENTORY_MAIN", "RMU_WEAPON_INVENTORY_REMOUNT",
        "RMU_WEAPON_INVENTORY_WEAPON_RETRIVE", "RMU_WEAPON_INVENTORY_WEAPON_VIEW",
    ],
    bcolors.LIGHTPURPLE: [
        "RMU_COSMETIC_EQUIPMENT_MAIN", "RMU_COSMETIC_EQUIPMENT_PENDING",
        "RMU_NEW_TEAMMATE_NOTIFY", "RMU_NEW_TEAMMATE_NOTIFY_DEEQUIP", "RMU_NEW_TEAMMATE_NOTIFY_INFO",
    ],
    bcolors.BLUE: [
        "RMU_OUTPOST_CLEAR", "RMU_OUTPOST_OVERVIEW", "RMU_OUTPOST_REGISTER_1",
        "RMU_OUTPOST_REGISTER_2", "RMU_OUTPOST_REGISTER_3", "RMU_OUTPOST_REGISTER_SUM",
        "RMU_OUTPOST_REMOVAL",
    ],
    bcolors.RED: [
        "RMU_OPERATOR_DIED_MAIN", "RMU_OPERATOR_DIED_CONFIRM", "RMU_OPERATOR_DIED_WEAPONS", "RMU_RESET_SAVE", "RMU_RESET_SAVE_DONE", "RMU_SKELL_RAID", "RMU_SKELL_RAID_SKIN", "RMU_CAPTURED", "RMU_SQUAD_HINT",
        "REGISTER_KILLS_CURRENT", "REGISTER_KILLS_PIVOT", "REGISTER_HEADSHOTS_CURRENT", "REGISTER_HEADSHOTS_PIVOT",
        "REGISTER_CQC_CURRENT", "REGISTER_CQC_PIVOT",
    ],
}
PAGE_COLORS = {page: color for color, pages in PAGE_GROUP_COLORS.items() for page in pages}

initial_page_id = ""
console_prompts = {}
string_messages = {}

# Explicit list of all page modules. Needed for the frozen EXE (PyInstaller), where pages/page_data can not be scanned.
# New page = add its module name here.
PAGE_MODULES = [
    "REGISTER_CQC_CURRENT",
    "REGISTER_CQC_PIVOT",
    "REGISTER_HEADSHOTS_CURRENT",
    "REGISTER_HEADSHOTS_PIVOT",
    "REGISTER_KILLS_CURRENT",
    "REGISTER_KILLS_PIVOT",
    "RMU_CONFISCATION_OVERVIEW",
    "RMU_COSMETIC_EQUIPMENT_MAIN",
    "RMU_COSMETIC_EQUIPMENT_PENDING",
    "RMU_ENTRY",
    "RMU_EXIT_MESSAGE",
    "RMU_JOB_OFFERINGS_MAIN",
    "RMU_JOB_HDG_NOTICE",
    "RMU_JOB_OFFERINGS_REQUIREMENTS_VIEW",
    "RMU_MENUE",
    "RMU_NEW_TEAMMATE_NOTIFY",
    "RMU_NEW_TEAMMATE_NOTIFY_DEEQUIP",
    "RMU_NEW_TEAMMATE_NOTIFY_INFO",
    "RMU_OPERATOR_DIED_CONFIRM",
    "RMU_OPERATOR_DIED_MAIN",
    "RMU_OPERATOR_DIED_WEAPONS",
    "RMU_OUTPOST_CLEAR",
    "RMU_OUTPOST_OVERVIEW",
    "RMU_OUTPOST_REGISTER_1",
    "RMU_OUTPOST_REGISTER_2",
    "RMU_OUTPOST_REGISTER_3",
    "RMU_OUTPOST_REGISTER_SUM",
    "RMU_OUTPOST_REMOVAL",
    "RMU_PERMITTED_BUY",
    "RMU_RESET_SAVE",
    "RMU_RESET_SAVE_DONE",
    "RMU_SEE_RULES",
    "RMU_SEE_SETTINGS_MAIN",
    "RMU_SEE_SETTINGS_PENDING",
    "RMU_SELL_RESSOURCE_MAIN",
    "RMU_SELL_SUMMARY",
    "RMU_SKELL_RAID",
    "RMU_SKELL_RAID_SKIN",
    "RMU_CAPTURED",
    "RMU_SQUAD_HINT",
    "RMU_SQUAD_SELECT",
    "RMU_STATISTICS",
    "RMU_TIPPS",
    "RMU_TIPPS_JOBS",
    "RMU_TIPPS_UNLOCKS",
    "RMU_WEAPON_INVENTORY_MAIN",
    "RMU_WEAPON_INVENTORY_REMOUNT",
    "RMU_WEAPON_INVENTORY_WEAPON_RETRIVE",
    "RMU_WEAPON_INVENTORY_WEAPON_VIEW",
    "RMU_WEAPON_STORE",
]

for module_name in PAGE_MODULES:
    module = __import__(f"pages.page_data.{module_name}", fromlist=(module_name))
    string_messages.update({module_name: module.message})
    if "cons_prompt" in module.pd:
        module.pd["cons_prompt"].color = PAGE_COLORS.get(module_name, bcolors.WHITE)
    console_prompts[module_name] = module.pd
    if module.initial_pr:
        initial_page_id = module_name