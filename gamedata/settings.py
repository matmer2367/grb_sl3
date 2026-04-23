from . import settings_menue_register 

SETTING_KEY_CAN_USE_DRONE = 0
SETTING_KEY_CAN_USE_NIGHTVISION = 1
SETTING_KEY_CAN_OPEN_MAP = 2
SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE = 3
SETTING_KEY_CAN_GRAB_ENEMIES = 4
SETTING_KEY_CAN_USE_CLOSE_COMBAT = 5
SETTING_KEY_CAN_USE_CLASS_TECHNIQUE = 6
SETTING_KEY_CAN_MARK_SYNCSHOT = 7

SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT = 8
SETTING_WORLDPARAMS_AZRAEL_PATROULS_ARE_ACTIVE = 9
SETTING_WORLDPARAMS_HELICOPTER_PATROULS_ARE_ACTIVE = 10
SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE = 11
SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE = 12

SETTING_CROSSHAIR = 13
SETTING_HITMARKER = 14
SETTING_HUD_STAMINA_CONSUMPTION = 15
SETTING_WEAPON_OBJECT_VIEW = 16
SETTING_GADGED_INFORMATION = 17
SETTING_CLASS_TECHNIQUE = 18

SETTING_REMINDER = 19

SETTING_DETECTION_GAUGE = 20
SETTING_WARNING_MESSAGE = 21

SETTING_3D_MARKERS_LOOT = 22
SETTING_INTERACTION_SHADER = 23

SETTING_LOOT_NOTIFICATION = 24

SETTING_EXP_MODULE = 25

SETTING_HUD_MARKERS_ENEMIES = 26
SETTING_HUD_MARKERS_ALLIES = 27
SETTING_HUD_MARKERS_TEAMMATES = 28
SETTING_HUD_MARKERS_OBJECTIVES = 29
SETTING_HUD_MARKERS_COMMUNICATION = 20
SETTING_HUD_MARKERS_ALERTS = 31
SETTING_HUD_MARKERS_LOCATIONS = 32

SETTING_MINIMAP = 33
SETTING_MINIMAP_VISUAL = 34
SETTING_MINIMAP_LOOT_ICONS = 35
SETTING_MINIMAP_OBJECTIVE_ICONS = 36
SETTING_MINIMAP_COMMUNICATIONS_ICONS = 37
SETTING_MINIMAP_LOCATION_ICONS = 38
SETTING_MINIMAP_TEAMMATE_ICONS = 39
SETTING_MINIMAP_DETECTION_CLOUD = 40
SETTING_MINIMAP_ENEMY_ICONS = 41
SETTING_MINIMAP_ALLY_ICON = 42

SETTING_COOP_AND_SYNC_SHOT_MODULES = 43

SETTING_CURRENT_LOCATION = 44

SETTING_MAIN_WEAPONSLOTS = 45
SETTING_BANDAGE_QUANTITY = 46
SETTING_SPRINGES_HEAL_INJURIES = 47
SETTING_RISK_OF_INJURY = 48
SETTING_STAMINA_CONSUMPTION = 49
SETTING_HEALTH_REGENERATION = 50
SETTING_AMMO_LOSS_ON_RELOAD = 51
SETTING_DARKEST_NIGHT = 52

SETTING_TEAMMATES_SPECIAL_ABILITIES = 53
SETTING_TEAMMATES_SYNC_SHOT_WEAPON_DISPLAY = 54

SETTING_SHOP_AT_BIWOUAC = 55
SETTING_GARAGE_AT_BIWOUAC = 56

#TODO: CREATE OWN TABLE FOR TEAMMATES MANAGEMENT AND NUMBERS
#SETTING_TEAMMATES_NUMBER = 47

C_TITLE = 0
C_MENUE_REGISTER_ID = 1
C_PATH_STR = 2

R_LENGTH = C_PATH_STR+1

data = [
    "can use drone", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => drone => deploy drone",
    "can use nightvision", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => items => cycle vision mode",
    "can open map", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => player => menues and hud => open tacmap",
    "can use optical camouflage", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => items => optical camo (hud shortcut)",
    "can grab enemies", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => grab enemy",
    "can use close combat", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => cqc",
    "can can use class technique", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => class technique",
    "can can mark syncshot", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => squad => ping / mark for sync shot",

    "drone presence", settings_menue_register.WORLD_PARAMETERS, "world parameters",
    "azrael patrols frequency", settings_menue_register.WORLD_PARAMETERS, "world parameters",
    "helicopter patrols frequency", settings_menue_register.WORLD_PARAMETERS, "world parameters",
    "operation amber sky", settings_menue_register.WORLD_PARAMETERS, "world parameters",
    "resistance!", settings_menue_register.WORLD_PARAMETERS, "world parameters",

    "crosshair", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    "hitmarker", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    "endurance", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    "weapon object view", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    "gadged information", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    "class technique", settings_menue_register.INTERFACE, "crosshair, stamina, weapon and technique",
    
    "reminder", settings_menue_register.INTERFACE, "mission reminder",
    
    "detection gauge", settings_menue_register.INTERFACE, "detection and warning",
    "warning message", settings_menue_register.INTERFACE, "detection and warning",
    
    "3d marker - loot", settings_menue_register.INTERFACE, "loot - markers and shader",
    "interaction shader", settings_menue_register.INTERFACE, "loot - markers and shader",

    "loot notification", settings_menue_register.INTERFACE, "loot notification",

    "exp module", settings_menue_register.INTERFACE, "xp module",

    "hud markers - enemies", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - allies", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - teammates", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - objectives", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - communication", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - alerts", settings_menue_register.INTERFACE, "hud markers",
    "hud markers - locations", settings_menue_register.INTERFACE, "hud markers",

    "minimap", settings_menue_register.INTERFACE, "maps",
    "minimap visual", settings_menue_register.INTERFACE, "maps",
    "minimap - loot icons", settings_menue_register.INTERFACE, "maps",
    "minimap - objective icons", settings_menue_register.INTERFACE, "maps",
    "minimap - communication icons", settings_menue_register.INTERFACE, "maps",
    "minimap - location icons", settings_menue_register.INTERFACE, "maps",
    "minimap - teammate icons", settings_menue_register.INTERFACE, "maps",
    "minimap - detection clouds", settings_menue_register.INTERFACE, "maps",
    "minimap - enemy icons", settings_menue_register.INTERFACE, "maps",
    "minimap - ally icons", settings_menue_register.INTERFACE, "maps",
    
    "coop and sync shot modules", settings_menue_register.INTERFACE, "coop and sync shot modules",

    "current location", settings_menue_register.INTERFACE, "notifications and locations",
    
    "main weapon slots", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "bandages quantity", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "syringes heal injury", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "risk of injury", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "stamina consumption", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "health regeneration", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "ammo loss on reload", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    "darkest night", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "tactical",
    
    "special abilities", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "teammates",
    "syncshot weapon display", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "teammates",
    
    "shop at bivouac", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "social & bivouacs",
    "garage at bivouac", settings_menue_register.TACTICAL_TEAMMATES_AND_BIWAK, "social & bivouacs",
]