from . import settings_menue_register 

SETTING_KEY_CAN_USE_DRONE = 0
SETTING_KEY_CAN_USE_NIGHTVISION = 1
SETTING_KEY_CAN_OPEN_MAP = 2
SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE = 3
SETTING_KEY_CAN_GRAB_ENEMIES = 4
SETTING_KEY_CAN_USE_CLOSE_COMBAT = 5
SETTING_KEY_CAN_USE_CLASS_TECHNIQUE = 6
SETTING_KEY_CAN_SWITCH_MUZZLE = 7
SETTING_KEY_CAN_MARK_SYNCSHOT = 8

SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT = 9
SETTING_WORLDPARAMS_AZRAEL_PATROULS_ARE_ACTIVE = 10
SETTING_WORLDPARAMS_HELICOPTER_PATROULS_ARE_ACTIVE = 11
SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE = 12
SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE = 13

SETTING_CROSSHAIR = 14
SETTING_HITMARKER = 15
SETTING_HUD_STAMINA_CONSUMPTION = 16
SETTING_WEAPON_OBJECT_VIEW = 17
SETTING_GADGED_INFORMATION = 18
SETTING_CLASS_TECHNIQUE = 19

SETTING_REMINDER = 20

SETTING_DETECTION_GAUGE = 21
SETTING_WARNING_MESSAGE = 22

SETTING_3D_MARKERS_LOOT = 23
SETTING_INTERACTION_SHADER = 24

SETTING_LOOT_NOTIFICATION = 25

SETTING_EXP_MODULE = 26

SETTING_HUD_MARKERS_ENEMIES = 27
SETTING_HUD_MARKERS_ALLIES = 28
SETTING_HUD_MARKERS_TEAMMATES = 29
SETTING_HUD_MARKERS_OBJECTIVES = 30
SETTING_HUD_MARKERS_COMMUNICATION = 31
SETTING_HUD_MARKERS_ALERTS = 32
SETTING_HUD_MARKERS_LOCATIONS = 33

SETTING_MINIMAP = 34
SETTING_MINIMAP_VISUAL = 35
SETTING_MINIMAP_LOOT_ICONS = 36
SETTING_MINIMAP_OBJECTIVE_ICONS = 37
SETTING_MINIMAP_COMMUNICATIONS_ICONS = 38
SETTING_MINIMAP_LOCATION_ICONS = 39
SETTING_MINIMAP_TEAMMATE_ICONS = 40
SETTING_MINIMAP_DETECTION_CLOUD = 41
SETTING_MINIMAP_ENEMY_ICONS = 42
SETTING_MINIMAP_ALLY_ICON = 43

SETTING_COOP_AND_SYNC_SHOT_MODULES = 44

SETTING_CURRENT_LOCATION = 45

SETTING_MAIN_WEAPONSLOTS = 46
SETTING_BANDAGE_QUANTITY = 47
SETTING_SPRINGES_HEAL_INJURIES = 48
SETTING_RISK_OF_INJURY = 49
SETTING_STAMINA_CONSUMPTION = 50
SETTING_HEALTH_REGENERATION = 51
SETTING_AMMO_LOSS_ON_RELOAD = 52
SETTING_DARKEST_NIGHT = 53

SETTING_TEAMMATES_SPECIAL_ABILITIES = 54
SETTING_TEAMMATES_SYNC_SHOT_WEAPON_DISPLAY = 55

SETTING_SHOP_AT_BIWOUAC = 56
SETTING_GARAGE_AT_BIWOUAC = 57

# gameplay tab (always fixed, see rule in unlockings_scoretable_base)
SETTING_GEAR_LEVEL = 58
SETTING_DIFFICULTY_ENEMIES = 59
SETTING_EXPLORATION_MODE = 60


#TODO: CREATE OWN TABLE FOR TEAMMATES MANAGEMENT AND NUMBERS
#SETTING_TEAMMATES_NUMBER = 47

C_TITLE = 0
C_MENUE_REGISTER_ID = 1
C_PATH_STR = 2

R_LENGTH = C_PATH_STR+1

data = [
    "use drone", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => drone => deploy drone",
    "use nightvision", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => items => cycle vision mode",
    "open map", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => player => menues and hud => open tacmap",
    "use optical camouflage", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => items => optical camo (hud shortcut)",
    "grab enemies", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => grab enemy",
    "use close combat", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => cqc",
    "can use class technique", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => class technique",
    "can switch muzzle", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => combat => switch muzzle (while aiming)",
    "can mark syncshot", settings_menue_register.KEYBOARD_AND_MOUSE, "customize controls => combat & squad => squad => ping / mark for sync shot",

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

    "gear level", settings_menue_register.GAMEPLAY, "gameplay",
    "difficulty - enemies", settings_menue_register.GAMEPLAY, "gameplay",
    "exploration mode", settings_menue_register.GAMEPLAY, "gameplay",
]