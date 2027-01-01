from . import unlocking_types as type, unlocking_conditions as cond, settings, setting_states, cosmetic_slots, cosmetics, cosmetic_random_sets, weapons, weapon_attachements, items, vehicles, classes

C_UNLOCKING_TYPE = 0
C_UNLOCKING_CONDITION_ID = 1
C_SLOT_ID = 2
C_VALUE_ID = 3

R_LENGTH = C_VALUE_ID+1

data = [
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_OPEN_MAP, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_GRAB_ENEMIES, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_USE_CLOSE_COMBAT, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_SWITCH_MUZZLE, setting_states.SETSTATE_KEY_NUMLOCK,
    type.SETTING, cond.BASE, settings.SETTING_KEY_CAN_MARK_SYNCSHOT, setting_states.SETSTATE_KEY_NUMLOCK,

    type.SETTING, cond.BASE, settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, setting_states.SETSTATE_INACTIVE,
    type.SETTING, cond.BASE, settings.SETTING_WORLDPARAMS_AZRAEL_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_INACTIVE,
    type.SETTING, cond.BASE, settings.SETTING_WORLDPARAMS_HELICOPTER_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_INACTIVE,
    type.SETTING, cond.BASE, settings.SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE, setting_states.SETSTATE_INACTIVE,
    type.SETTING, cond.BASE, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE, setting_states.SETSTATE_INACTIVE,

    type.SETTING, cond.BASE, settings.SETTING_CROSSHAIR, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_HITMARKER, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_HUD_STAMINA_CONSUMPTION, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_WEAPON_OBJECT_VIEW, setting_states.SETSTATE_ALWAYS,
    type.SETTING, cond.BASE, settings.SETTING_GADGED_INFORMATION, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_REMINDER, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_DETECTION_GAUGE, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_WARNING_MESSAGE, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_3D_MARKERS_LOOT, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_INTERACTION_SHADER, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_LOOT_NOTIFICATION, setting_states.SETSTATE_DYNAMIC,

    type.SETTING, cond.BASE, settings.SETTING_EXP_MODULE, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_ENEMIES, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_ALLIES, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_TEAMMATES, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_OBJECTIVES, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_COMMUNICATION, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_ALERTS, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_HUD_MARKERS_LOCATIONS, setting_states.SETSTATE_DYNAMIC,

    type.SETTING, cond.BASE, settings.SETTING_MINIMAP, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_VISUAL, setting_states.SETSTATE_DEFAULT,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_LOOT_ICONS, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_OBJECTIVE_ICONS, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_COMMUNICATIONS_ICONS, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_LOCATION_ICONS, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_TEAMMATE_ICONS, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_DETECTION_CLOUD, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_ENEMY_ICONS, setting_states.SETSTATE_NEVER,
    type.SETTING, cond.BASE, settings.SETTING_MINIMAP_ALLY_ICON, setting_states.SETSTATE_DYNAMIC,

    type.SETTING, cond.BASE, settings.SETTING_COOP_AND_SYNC_SHOT_MODULES, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_CURRENT_LOCATION, setting_states.SETSTATE_NEVER,

    type.SETTING, cond.BASE, settings.SETTING_MAIN_WEAPONSLOTS, setting_states.SETSTATE_1,
    type.SETTING, cond.BASE, settings.SETTING_BANDAGE_QUANTITY, setting_states.SETSTATE_FEW,
    type.SETTING, cond.BASE, settings.SETTING_SPRINGES_HEAL_INJURIES, setting_states.SETSTATE_OFF,
    type.SETTING, cond.BASE, settings.SETTING_RISK_OF_INJURY, setting_states.SETSTATE_OFTEN,
    type.SETTING, cond.BASE, settings.SETTING_STAMINA_CONSUMPTION, setting_states.SETSTATE_EXTREME,
    type.SETTING, cond.BASE, settings.SETTING_HEALTH_REGENERATION, setting_states.SETSTATE_NONE,
    type.SETTING, cond.BASE, settings.SETTING_AMMO_LOSS_ON_RELOAD, setting_states.SETSTATE_ON,
    type.SETTING, cond.BASE, settings.SETTING_DARKEST_NIGHT, setting_states.SETSTATE_ON,

    type.SETTING, cond.BASE, settings.SETTING_TEAMMATES_SPECIAL_ABILITIES, setting_states.SETSTATE_OFF,
    type.SETTING, cond.BASE, settings.SETTING_TEAMMATES_SYNC_SHOT_WEAPON_DISPLAY, setting_states.SETSTATE_OFF,

    type.SETTING, cond.BASE, settings.SETTING_SHOP_AT_BIWOUAC, setting_states.SETSTATE_ALL,
    type.SETTING, cond.BASE, settings.SETTING_GARAGE_AT_BIWOUAC, setting_states.SETSTATE_EREWHON_ONLY,

    type.SETTING, cond.BASE, settings.SETTING_GEAR_LEVEL, setting_states.SETSTATE_ON,
    type.SETTING, cond.BASE, settings.SETTING_DIFFICULTY_ENEMIES, setting_states.SETSTATE_EXTREME,
    type.SETTING, cond.BASE, settings.SETTING_EXPLORATION_MODE, setting_states.SETSTATE_NOT_GUIDED,

    type.COSMETIC, cond.BASE, cosmetic_slots.GENDER, cosmetics.GENDER_MALE,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.FACE, cosmetic_random_sets.SET_MALE_FACE,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.EYECOLOR, cosmetic_random_sets.SET_EYECOLOR,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.HAIR, cosmetic_random_sets.SET_HAIR_MALE,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.FACIAL_HAIR, cosmetic_random_sets.SET_FACIAL_HAIR,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.HAIR_COLOR, cosmetic_random_sets.SET_HAIR_COLOR,
    type.COSMETIC, cond.BASE, cosmetic_slots.FACIAL_DETAILS, cosmetics.FACIAL_DETAILS_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.FACIAL_PAINT, cosmetics.FACIAL_PAINT_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.LEFT_ARM_TATTOO, cosmetics.LEFT_ARM_TATTOO_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.RIGHT_ARM_TATTOO, cosmetics.RIGHT_ARM_TATTOO_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.VESTS, cosmetics.VESTS_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.VESTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.HANDS, cosmetics.HANDS_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.HANDS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.PANTS, cosmetics.PANTS_SURVIVOR_PANTS,
    type.COSMETIC, cond.BASE, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.SHOES, cosmetics.SHOES_LIGHTWEIGHT_BOOTS,
    type.COSMETIC, cond.BASE, cosmetic_slots.SHOES_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.HEADSET, cosmetics.HEADSET_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.HEADSET_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.GLASSES, cosmetics.GLASSES_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.GLASSES_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.BACKPACK, cosmetics.BACKPACK_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.BACKPACK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.TOP, cosmetics.TOP_WORN_T_SHIRT,
    type.COSMETIC, cond.BASE, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.BASE, cosmetic_slots.PATCHES, cosmetics.PATCHES_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.NVG, cosmetics.NVG_NONE,
    type.COSMETIC, cond.BASE, cosmetic_slots.NVG_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC_RANDOM_PERMA, cond.BASE, cosmetic_slots.CQC, cosmetic_random_sets.SET_CQC,
    type.COSMETIC, cond.BASE, cosmetic_slots.CQC_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_4_AC, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_416, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_416_ASSAULT_SPECIAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_416_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_516, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_516_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_553, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_805_BREN, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_A2, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_A2_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AC_AR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_ACR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_ACR_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK47, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK47_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK47_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK74, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK74_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AR_18, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_ARX200, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AUG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AUG_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_AK74_ASSAULT_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_FAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_G2, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_G36C, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_K1A, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_KOBLIN, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_L85_C, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_M4A1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_M4A1_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_M4A1_CQC, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_M4A1_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MDR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MK17, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MK17_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MK17_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MK17_SHORTY_GARGOYLE, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_MK18, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_RESISTANCE_ASR_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SC_20K, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SC_40K, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SR_3M, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SR_3M_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SILVER_STAKE, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_SILVER_STAKE_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_TAVOR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_TAVOR_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.ASR_VHSD2, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_5P7_USG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_BAILIFF_410, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_C_SFP, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_C_SFP_BAAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_DESERT_EAGLE, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_F40, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_GIBSONS_M9, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_M1911, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_M1911_PROMISE, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_M9, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_MK_23, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_MAXIM_9, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_MAXIM_9_ECHELON, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_P227, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_P320, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_P45T, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_PX4, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_SC_IS_HDG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_SHARP_THUNDER, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_STAINLESS_EXTENDED_P45, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.HDG_USP_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_6P41, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_CTMMG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_CTMMG_BAAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_L86A1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_MG121, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_MK48, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_MK48_COMPACT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_MK48_SAW, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_STONER, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_STONER_COMPACT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.LMG_T95, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_ACS12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_BOSG12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_KSG12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_M4, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_M4_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_M4_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_M590A1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_RU12SG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_RU12SG_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_SASG12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_SPAS_12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.STG_SILVERBACKS_KSG12, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_BULLPUP_PDR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_ECHELON_SMG, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_FLYCATCHERS_P90, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_HONEY_BADGER, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_HONEY_BADGER_BROWN, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_MP5, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_MP5_SHD, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_MP7, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_MPX, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_MPX_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_P90, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3_CQC, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3_TACTICAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_SN_9MM, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_UMP, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_UMP_CQC, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_UZI_9MM, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_VECTOR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_VECTOR_SHORTY, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SMG_VECTOR_QUANTUM, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_HTI, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_L115A3, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_M82, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_M82_CERBERUS, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_MSR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_PALADIN_9_SNR, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_PALADIN_9_SNR_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_RECON_A1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_SR_1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_SCORPIO, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_TAC50, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_TAC50_BROWN, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_VSK_50, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.SNR_ZASTAVA_M93, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_416_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_553_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_553_SCOUT_SENTINEL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_AK74_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_AUG_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_FRF2, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_G28, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_G28_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_G28_SCOUT_WOLVES, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_G28_WILDERNESS, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_G36C_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_M110, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_M4A1, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_MK14, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_MK14_ASSAULT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_MK14_ASSAULT_BROWN, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_MK17_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_OTS_O3, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_SR_3M_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_SVD_63, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_SVD_63_PATCHWORK, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_SCORPIO_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_SCORPIO_SCOUT_QUIET, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.DMR_TAVOR_SCOUT, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.GRL_MGL, False,
    type.WEAPON_BUY_PERMISSION, cond.BASE, weapons.GRL_MGL_QUANTUM, False,

    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_4_AC, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_416, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_416_ASSAULT_SPECIAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_416_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_516, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_516_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_553, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_805_BREN, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_A2, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_A2_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AC_AR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_ACR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_ACR_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK47, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK47_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK47_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK74, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK74_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AR_18, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_ARX200, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AUG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AUG_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_AK74_ASSAULT_SURVIVAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_FAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_G2, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_G36C, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_K1A, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_KOBLIN, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_L85_C, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_M4A1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_M4A1_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_M4A1_CQC, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_M4A1_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MDR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MK17, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MK17_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MK17_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MK17_SHORTY_GARGOYLE, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_MK18, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_RESISTANCE_ASR_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SC_20K, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SC_40K, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SR_3M, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SR_3M_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SILVER_STAKE, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_SILVER_STAKE_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_TAVOR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_TAVOR_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.ASR_VHSD2, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_5P7_USG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_BAILIFF_410, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_C_SFP, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_C_SFP_BAAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_DESERT_EAGLE, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_F40, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_GIBSONS_M9, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_M1911, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_M1911_PROMISE, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_M9, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_MK_23, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_MAXIM_9, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_MAXIM_9_ECHELON, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_P227, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_P320, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_P45T, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_PX4, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_SC_IS_HDG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_SHARP_THUNDER, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_STAINLESS_EXTENDED_P45, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.HDG_USP_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_6P41, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_CTMMG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_CTMMG_BAAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_L86A1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_MG121, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_MK48, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_MK48_COMPACT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_MK48_SAW, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_STONER, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_STONER_COMPACT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.LMG_T95, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_ACS12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_BOSG12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_KSG12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_M4, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_M4_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_M4_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_M590A1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_RU12SG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_RU12SG_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_SASG12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_SPAS_12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.STG_SILVERBACKS_KSG12, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_BULLPUP_PDR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_ECHELON_SMG, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_FLYCATCHERS_P90, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_HONEY_BADGER, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_HONEY_BADGER_BROWN, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_MP5, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_MP5_SHD, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_MP7, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_MPX, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_MPX_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_P90, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3_CQC, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_SCORPION_EVO3_TACTICAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_SN_9MM, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_UMP, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_UMP_CQC, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_UZI_9MM, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_VECTOR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_VECTOR_SHORTY, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SMG_VECTOR_QUANTUM, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_HTI, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_L115A3, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_M82, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_M82_CERBERUS, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_MSR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_PALADIN_9_SNR, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_PALADIN_9_SNR_SURVIVAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_RECON_A1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_SR_1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_SCORPIO, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_TAC50, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_TAC50_BROWN, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_VSK_50, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.SNR_ZASTAVA_M93, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_416_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_553_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_553_SCOUT_SENTINEL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_AK74_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_AUG_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_FRF2, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_G28, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_G28_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_G28_SCOUT_WOLVES, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_G28_WILDERNESS, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_G36C_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_M110, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_M4A1, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_MK14, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_MK14_ASSAULT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_MK14_ASSAULT_BROWN, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_MK17_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_OTS_O3, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_SR_3M_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_SVD_63, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_SVD_63_PATCHWORK, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_SCORPIO_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_SCORPIO_SCOUT_QUIET, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.DMR_TAVOR_SCOUT, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.GRL_MGL, False,
    type.WEAPON_USAGE_PERMISSION, cond.BASE, weapons.GRL_MGL_QUANTUM, False,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_388_CONTROL_SHIELD, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_566_CONTROL_SHIELD, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_762_CONTROL_SHIELD, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_ASR_COMPENSATOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_ASR_FLASH_HIDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_ASR_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_ASR_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_DMR_COMPENSATOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_DMR_FLASH_HIDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_DMR_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_DMR_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HDG_COMPENSATOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HDG_FLASH_HIDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HDG_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_HIVE_SILENCER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_KILIM_SILENCER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_LMG_COMPENSATOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_LMG_FLASH_HIDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_LMG_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_LMG_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_MK14_TERMINATOR_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_PRISM_SILENCER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_RIPPLES_SILENCER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SMG_COMPENSATOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SMG_FLASH_HIDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SMG_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SMG_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SNR_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SNR_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_SNR_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_STG_MUZZLE_BRAKE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_STG_STANDARD_MUZZLE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MUZZLE_STG_SUPPRESSOR, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.RAILS_ATPIALX3, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.RAILS_MAWL_DA, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.RAILS_PEQ_15, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.RAILS_RAIL_COVER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.RAILS_RANGE_FINDER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_ACSS_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_COMPM4_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_DIGITAL_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_DUAL_RANGE_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_EXP3XG33_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_EXPS3, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_FUTURISTIC_CLOSED_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_FUTURISTIC_OPEN_VIEW_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_LEUPOLD_HOLO_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_MH1_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_MICROT1_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_MICROTXG33_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_PANORAMIC_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_RU_COLLIMATOR_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_RU_LONG_RANGE_FOV_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_RU_LONG_RANGE_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_RU_RED_DOT_G33_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_RU_RED_DOT_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_SLX5_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_T5XI_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_TA31H_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_TARS101, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.SCOPES_VC16_SIGHT, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_AFG_2_ANGLED_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_BIPOD, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_BIPOD_AND_FOREGRIP_COMBO, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_GRIP_POD, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_LIGHTWEIGHT_VERTICAL_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_PTK_ANGLED_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_RU_VERTICAL_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_RVG_VERTICAL_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_ROUNDED_ANGLED_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_SHIFT_ANGLED_SHORT_GRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_SHIFT_VERTICAL_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_STFG_ANGLED_GRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_TACTICAL_VERTICAL_FOREGRIP, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_UNDERBARREL_GRENADE_LAUNCHER, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_UNDERBARREL_RAIL, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.UNDERBARREL_UNDERBARREL_SHOTGUN, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_ASR_100_ROUNDS_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_ASR_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_ASR_SMALL_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_DMR_SMALL_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_HDG_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_LMG_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_LMG_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_SMG_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_SMG_SMALL_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_SNR_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_SNR_STANDARD_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_STG_EXTENDED_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_STG_SMALL_MAGAZINE, False,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASE, weapon_attachements.MAGAZINE_STG_STANDARD_MAGAZINE, False,

    type.ITEM_BUY_PERMISSION, cond.BASE, items.BREACH_TORCH, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.SYRINGE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.DIV_LURE, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.FLASHBANG, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.EMP_GRENADE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.SYNC_SHOT_DRONE, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.ROCKET_LAUNCHER, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.FRAG_GRENADE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.MINE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.C4_CHARGE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.SYRINGE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.C4_CHARGE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.FRAG_GRENADE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.MINE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.INTEL_GRENADE, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.BANDAGE, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.EMP_GRENADE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.BASE, items.EMP_GRENADE_MK3, False,

    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FLYING_BLACKLIST_MK_II_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FLYING_OPHEIS_MK_II_RUSSIAN, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FLYING_OVERSEER_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FLYING_OVERSEER_ROCKETS_MK_II_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_IC_8_INCURSION_RUSSIAN, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_LANDSCAPE_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_ABIDER, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_LANDSCAPE_MK_II_RUSSIAN, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_GX_SPIDER_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_GX_SPIDER_JUNGLE, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_GX_SPIDER_HILL, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_GX_SPIDER_DESERT, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_GX_SPIDER_SNOW, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_LC_4_COERSION_RUSSIAN, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_LC_4_COERSION_OUTCAST, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_BOSON_STANDARD, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.FOUR_WHEELS_BLAZE_SNAKE, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_TRAIL_TX, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_TREIL_TX_JUNGLE, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_TREIL_TX_HILL, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_TREIL_TX_DESERT, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_TREIL_TX_SNOW, False,
    type.VEHICLE_TO_SPAWN, cond.BASE, vehicles.TWO_WHEELS_VECTORBLADE_STANDARD, False,

    type.CLASS_TO_USE, cond.BASE, None, classes.PANTHER,

    type.RULE_IN_TEXT, cond.BASE, 0, "No Timeskips during 6:00 - 19:00",
    type.RULE_IN_TEXT, cond.BASE, 1, "No fast travels allowed",
    type.RULE_IN_TEXT, cond.BASE, 2, "No entering of snow biomes allowed when having tshirt cosmetic. When jacket or long sleves equiped, then it is allowed",
    type.RULE_IN_TEXT, cond.BASE, 4, "You are not allowed to clean your weapons except the first time when the retrival message intructs you to do it",
    type.RULE_IN_TEXT, cond.BASE, 6, "You cannot buy any weapons without [WEAPON INVENTORY] giving you the instruction for it",
    type.RULE_IN_TEXT, cond.BASE, 7, "You should not change the attachments of your weapons inside your inventory, unless the menus instruct you to do so",
    type.RULE_IN_TEXT, cond.BASE, 8,"Looted weapons always have the standard attachements to it, so if you want to use them and they are permitted, equip these attachements:\n"
    "- [MUZZLE]: STANDARD MUZZLE\n"
    "- [RAILS]: RAIL COVER\n"
    "- [SCOPES]: BUILT-IN IRONSIGHT / FOLDING IRONSIGHT\n"
    "\t(If using DMR or Sniper without having these optics selectable, use SLX5)\n"
    "- [UNDERBARRELS]: UNDERBARREL RAIL\n"
    "- [MAGAZINES]: STANDARD MAGAZINE\n"
    "If your permitted weapon cannot be fitted with these attachements, confiscate the weapon first and then retrieve it from there. When you retrieve it, the correct attachements for it are shown and set up.",
    type.RULE_IN_TEXT, cond.BASE, 10, "As soon as you find a permitted weapon and want to use it (equipped with the attachements from rule {rule:8}), register it in [REGISTER WEAPONS IN USE]. Do this every time you change the weapons you carry. The registered weapons belong to the character you currently play",
    type.RULE_IN_TEXT, cond.BASE, 11, "In missions where you have to protect stationed NPCs for a certain time, dying does not count as an operator death. Do not report it with [MY OPERATOR DIED], just keep playing the mission",

    # Brutality levels no team
    type.COSMETIC, cond.BR_0, cosmetic_slots.FACIAL_PAINT, cosmetics.FACIAL_PAINT_BLACK_PAINT_B,
    type.COSMETIC, cond.BR_1, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_RED,
    type.COSMETIC, cond.BR_2, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.BR_3, cosmetic_slots.CQC, cosmetics.CQC_BESH_WEDGE,
    type.COSMETIC, cond.BR_4, cosmetic_slots.VESTS_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.BR_4, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.BR_4, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_RED,

    #gadged buy persmissionts BR block
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.BREACH_TORCH, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.SYRINGE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.DIV_LURE, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.FLASHBANG, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.EMP_GRENADE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.SYNC_SHOT_DRONE, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.ROCKET_LAUNCHER, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.FRAG_GRENADE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.MINE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.C4_CHARGE_MK1, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.SYRINGE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.C4_CHARGE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.FRAG_GRENADE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.MINE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.INTEL_GRENADE, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.BANDAGE, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.EMP_GRENADE_MK2, False,
    type.ITEM_BUY_PERMISSION, cond.NO_BUY_BR_BLOCK, items.EMP_GRENADE_MK3, False,
    
    # CQC BR
    type.SETTING, cond.CQC_BR, settings.SETTING_KEY_CAN_GRAB_ENEMIES, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.CQC_BR, settings.SETTING_KEY_CAN_USE_CLOSE_COMBAT, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SQUAD_CLOSE_COMBAT_UNLOCK, settings.SETTING_KEY_CAN_USE_CLOSE_COMBAT, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SQUAD_GRAB_ENEMIES_UNLOCK, settings.SETTING_KEY_CAN_GRAB_ENEMIES, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.REBEL_CLOSE_COMBAT_UNLOCK, settings.SETTING_KEY_CAN_USE_CLOSE_COMBAT, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.REBEL_GRAB_ENEMIES_UNLOCK, settings.SETTING_KEY_CAN_GRAB_ENEMIES, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.REBEL_DRONE_UNLOCK, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.REBEL_NIGHTVISION_UNLOCK, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_USER_SPECIFIED,

    # WORLD parameters
    type.SETTING, cond.WORLD_PARAMS_LVL_1_REBELLS, settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.WORLD_PARAMS_LVL_2_REBELLS, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.WORLD_PARAMS_LVL_3_REBELLS, settings.SETTING_WORLDPARAMS_RESISTANCE_IS_ACTIVE, setting_states.SETSTATE_INACTIVE,
    type.SETTING, cond.WORLD_PARAMS_LVL_3_REBELLS, settings.SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE, setting_states.SETSTATE_ACTIVE,

    type.SETTING, cond.WORLD_PARAMS_LVL_1_SKELL, settings.SETTING_WORLDPARAMS_HELICOPTER_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.WORLD_PARAMS_LVL_2_SKELL, settings.SETTING_WORLDPARAMS_AZRAEL_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.WORLD_PARAMS_LVL_3_SKELL, settings.SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE, setting_states.SETSTATE_ACTIVE,

    # Player no Team clothing progression
    type.COSMETIC, cond.NT_CL_T1, cosmetic_slots.TOP, cosmetics.TOP_FIXITS_SHIRT,
    type.COSMETIC, cond.NT_CL_T1, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_OLIVE_GREEN,

    type.COSMETIC, cond.NT_CL_T2, cosmetic_slots.TOP, cosmetics.TOP_LUMBERJACK_SHIRT,

    type.COSMETIC, cond.NT_CL_V1, cosmetic_slots.VESTS, cosmetics.VESTS_DRONE_OPERATOR_LIGHT_VEST,

    type.COSMETIC, cond.NT_CL_P1, cosmetic_slots.PANTS, cosmetics.PANTS_5P11_TACTICAL_STRYKE_PANTS,
    type.COSMETIC, cond.NT_CL_P1, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    # Clothing after the exile: its own permanent track (no headwear, no patches). Stage 0 = right after the exile, 1-4 by CL counted from the reset.
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.TOP, cosmetics.TOP_WORN_T_SHIRT,
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.PANTS, cosmetics.PANTS_STRAP_SHORTS,
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_NONE,
    type.COSMETIC, cond.NT_EXILED, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.TOP, cosmetics.TOP_TANK_TOP,
    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.PANTS, cosmetics.PANTS_JEANS,
    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_NONE,
    type.COSMETIC, cond.NT_EXILE_CL_1, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.TOP, cosmetics.TOP_SOFT_SHELL,
    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.PANTS, cosmetics.PANTS_JEANS_KNEEPADS,
    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_SCARF_B,
    type.COSMETIC, cond.NT_EXILE_CL_2, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.TOP, cosmetics.TOP_CYRE_G4_COMBAT_SHIRT_ROLLED_UP,
    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.PANTS, cosmetics.PANTS_SURVIVOR_PANTS,
    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_CROSS_NOSE_BALACLAVA,
    type.COSMETIC, cond.NT_EXILE_CL_3, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.TOP, cosmetics.TOP_FLAYED_CHEST_PANTHER,
    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.PANTS, cosmetics.PANTS_FLAYED_LEGS_PANTHER,
    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,
    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.FACEMASK, cosmetics.FACEMASK_WOLF_MASK_A,
    type.COSMETIC, cond.NT_EXILE_CL_4, cosmetic_slots.FACEMASK_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,


    # Base Weapon unlocks
    type.WEAPON_USAGE_PERMISSION, cond.NT_NOT_EXILED, weapons.HDG_P227_SURVIVAL, True,
    type.WEAPON_BUY_PERMISSION, cond.NT_NOT_EXILED, weapons.HDG_P227_SURVIVAL, True,

    # NoTeam after the one-time exile (flag): P227 | Survival is gone, M1911 | Promise is the default. Tier weapons are
    # usage permission only (no armory purchase, the player has to FIND them). Exception: SPAS-12 shotgun is also buyable.
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.HDG_M1911_PROMISE, True,
    type.WEAPON_BUY_PERMISSION, cond.NT_EXILED, weapons.HDG_M1911_PROMISE, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.HDG_P45T, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.HDG_M9, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.STG_SPAS_12, True,
    type.WEAPON_BUY_PERMISSION, cond.NT_EXILED, weapons.STG_SPAS_12, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.SMG_UZI_9MM, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.DMR_G28_WILDERNESS, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.SNR_PALADIN_9_SNR, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.ASR_AK74, True,
    type.WEAPON_USAGE_PERMISSION, cond.NT_EXILED, weapons.DMR_FRF2, True,

    # Basic Attachements for pistol
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASIC_1, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASIC_1, weapon_attachements.RAILS_RAIL_COVER, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.BASIC_1, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, True,

    # Player gains trust from locals
    type.ITEM_BUY_PERMISSION, cond.NT_IBP_CNTR_1, items.BREACH_TORCH, True,
    type.ITEM_BUY_PERMISSION, cond.NT_IBP_CNTR_2, items.ROCKET_LAUNCHER, True,
    
    # Player can buy syringes no team
    type.ITEM_BUY_PERMISSION, cond.NT_H_MED_1, items.SYRINGE_MK1, True,

    # Player unlocks class ability
    type.SETTING, cond.NT_AS_C1, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.NT_AS_C1, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED, 

    # Player Nightvision unlock
    type.COSMETIC, cond.NT_NIGHTVISION_UNLOCK, cosmetic_slots.GLASSES, cosmetics.GLASSES_BALLISTIC_GOGGLES,
    type.SETTING, cond.NT_NIGHTVISION_UNLOCK, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.NT_NIGHTVISION_UNLOCK, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_USER_SPECIFIED,

    # Player Minimap Unlock
    type.COSMETIC, cond.NT_MINIMAP_UNLOCK, cosmetic_slots.GLASSES, cosmetics.GLASSES_BALLISTIC_GOGGLES,
    type.SETTING, cond.NT_MINIMAP_UNLOCK, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.NT_MINIMAP_UNLOCK, settings.SETTING_MINIMAP, setting_states.SETSTATE_DYNAMIC,

    # Player Detection Warning Unlock
    type.COSMETIC, cond.NT_DETECTION_WARNING_UNLOCK, cosmetic_slots.GLASSES, cosmetics.GLASSES_BALLISTIC_GOGGLES,
    type.SETTING, cond.NT_DETECTION_WARNING_UNLOCK, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC,
    type.SETTING, cond.NT_DETECTION_WARNING_UNLOCK, settings.SETTING_DETECTION_GAUGE, setting_states.SETSTATE_DYNAMIC, 
    type.COSMETIC, cond.NT_DETECTION_WARNING_UNLOCK, cosmetic_slots.GLASSES_COLOR, cosmetics.CLOTHING_COLOR_GREY,

    # Player OPT CAMO Unlock
    type.COSMETIC, cond.NT_OPT_CAMO_UNLOCK, cosmetic_slots.VESTS_COLOR, cosmetics.CLOTHING_COLOR_WHITE,
    type.COSMETIC, cond.NT_OPT_CAMO_UNLOCK, cosmetic_slots.VESTS, cosmetics.VESTS_COYOTE_CHEST_RIG,
    type.SETTING, cond.NT_OPT_CAMO_UNLOCK, settings.SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE, setting_states.SETSTATE_KEY_USER_SPECIFIED, 

    # Player Drone Unlock
    type.SETTING, cond.NT_DRONE_UNLOCK, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_USER_SPECIFIED, 

    # POLICE SCOUT STATS
    type.SETTING, cond.POLICE_SCOUT_BASE, settings.SETTING_GARAGE_AT_BIWOUAC, setting_states.SETSTATE_ALL,
    type.SETTING, cond.POLICE_SCOUT_BASE, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.POLICE_SCOUT_BASE, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_ALWAYS,

    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.TOP, cosmetics.TOP_CYRE_G4_COMBAT_SHIRT_ROLLED_UP,
    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_OLIVE_GREEN,
    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.PANTS, cosmetics.PANTS_ARMORED_HEAT_REGULATING_TACTIC_PANTS,
    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.PANTS_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.VESTS, cosmetics.VESTS_LIGHT_CARRIER_HARNESS,
    type.COSMETIC, cond.POLICE_SCOUT_BASE, cosmetic_slots.VESTS_COLOR, cosmetics.CLOTHING_COLOR_OLIVE_GREEN,

    type.WEAPON_BUY_PERMISSION, cond.POLICE_SCOUT_BASE, weapons.HDG_M9, True,
    type.WEAPON_USAGE_PERMISSION, cond.POLICE_SCOUT_BASE, weapons.HDG_M9, True,
    type.WEAPON_USAGE_PERMISSION, cond.POLICE_SCOUT_BASE, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_USAGE_PERMISSION, cond.POLICE_SCOUT_BASE, weapons.HDG_PX4, True,
    
    type.ITEM_BUY_PERMISSION, cond.POLICE_SCOUT_BASE, items.BANDAGE, True,
    type.ITEM_BUY_PERMISSION, cond.POLICE_SCOUT_BASE, items.SYRINGE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.POLICE_SCOUT_BASE, items.BREACH_TORCH, True,
    type.ITEM_BUY_PERMISSION, cond.POLICE_SCOUT_BASE, items.FLASHBANG, True,
    
    type.VEHICLE_TO_SPAWN, cond.POLICE_SCOUT_BASE, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, True,
    
    type.CLASS_TO_USE, cond.POLICE_SCOUT_BASE, None, classes.FIELD_MEDIC,

    # REBELLION ASSAULT
    type.COSMETIC, cond.REBELLION_ASSAULT_BASE, cosmetic_slots.VESTS, cosmetics.VESTS_ARMORED_DUAL_HARNESS_VEST,
    type.COSMETIC, cond.REBELLION_ASSAULT_BASE, cosmetic_slots.VESTS_COLOR, cosmetics.CLOTHING_COLOR_DEFAULT,

    type.SETTING, cond.REBELLION_ASSAULT_BASE, settings.SETTING_RISK_OF_INJURY, setting_states.SETSTATE_RARE,  

    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.HDG_PX4, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.SMG_UZI_9MM, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.ASR_AK12, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.LMG_MK48, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.STG_RU12SG, True,
    type.WEAPON_BUY_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.LMG_L86A1, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_BASE, weapons.LMG_L86A1, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MUZZLE_LMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MUZZLE_STG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MAGAZINE_LMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.MAGAZINE_STG_STANDARD_MAGAZINE, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.REBELLION_ASSAULT_BASE, weapon_attachements.UNDERBARREL_UNDERBARREL_RAIL, True,
    
    type.ITEM_BUY_PERMISSION, cond.REBELLION_ASSAULT_BASE, items.BANDAGE, True,
    type.COSMETIC, cond.REBELLION_ASSAULT_UPGRADES_I_START+0, cosmetic_slots.VESTS, cosmetics.VESTS_ARMORED_MARTEN_PLATE_CARRIER,
    type.SETTING, cond.REBELLION_ASSAULT_UPGRADES_I_START+1, settings.SETTING_MAIN_WEAPONSLOTS, setting_states.SETSTATE_2,
    type.WEAPON_BUY_PERMISSION, cond.REBELLION_ASSAULT_UPGRADES_I_START+2, weapons.DMR_AK74_SCOUT, True,
    type.WEAPON_USAGE_PERMISSION, cond.REBELLION_ASSAULT_UPGRADES_I_START+2, weapons.DMR_AK74_SCOUT, True,
    type.SETTING, cond.REBELLION_ASSAULT_UPGRADES_I_START+3, settings.SETTING_BANDAGE_QUANTITY, setting_states.SETSTATE_MANY,
    type.SETTING, cond.REBELLION_ASSAULT_UPGRADES_I_START+4, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.REBELLION_ASSAULT_UPGRADES_I_START+4, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_ALWAYS,
    
    type.CLASS_TO_USE, cond.REBELLION_ASSAULT_BASE, None, classes.ASSAULT,

    # SCOUT ENGINEERS
    type.COSMETIC, cond.SCOUT_ENGINEERS_BASE, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_TACTICAL_BANDANA,
    type.COSMETIC, cond.SCOUT_ENGINEERS_BASE, cosmetic_slots.BACKPACK, cosmetics.BACKPACK_FIXITS_PACK,
    type.SETTING, cond.SCOUT_ENGINEERS_BASE, settings.SETTING_MAIN_WEAPONSLOTS, setting_states.SETSTATE_2,   # the backpack carries a second main weapon

    type.WEAPON_USAGE_PERMISSION, cond.SCOUT_ENGINEERS_BASE, weapons.DMR_FRF2, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SCOUT_ENGINEERS_BASE, weapon_attachements.SCOPES_SLX5_SIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SCOUT_ENGINEERS_BASE, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, True,

    type.ITEM_BUY_PERMISSION, cond.SCOUT_ENGINEERS_BASE, items.BREACH_TORCH, True,
    type.ITEM_BUY_PERMISSION, cond.SCOUT_ENGINEERS_BASE, items.MINE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SCOUT_ENGINEERS_BASE, items.EMP_GRENADE_MK2, True,

    type.CLASS_TO_USE, cond.SCOUT_ENGINEERS_BASE, None, classes.PATHFINDER,
    type.ITEM_BUY_PERMISSION,cond.SCOUT_ENGINEERS_UPGRADES_I_START+0, items.EMP_GRENADE_MK1, True,
    type.SETTING, cond.SCOUT_ENGINEERS_UPGRADES_I_START+1, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SCOUT_ENGINEERS_UPGRADES_I_START+1, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_ALWAYS,

    # TECH ENGINEERS CLOUD, see unlocking_conditions.TECH_ENGINEERS_CLOUD_UNLOCK
    type.SETTING, cond.TECH_ENGINEERS_CLOUD_UNLOCK, settings.SETTING_MINIMAP_DETECTION_CLOUD, setting_states.SETSTATE_DYNAMIC,

    # TEAM ECHELON BASE
    type.CLASS_TO_USE, cond.TEAM_ECHELON_BASE, None, classes.PANTHER,

    type.COSMETIC, cond.TEAM_ECHELON_BASE, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_BLACK,

    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.HDG_PX4, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.HDG_C_SFP, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.SMG_ECHELON_SMG, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_FAL, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.SNR_L115A3, True,
    
    type.WEAPON_BUY_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_SC_20K, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_SC_20K, True,
    type.WEAPON_BUY_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_AR_18, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_AR_18, True,
    type.WEAPON_BUY_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_M4A1_ASSAULT, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_M4A1_ASSAULT, True,
    type.WEAPON_BUY_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_416, True,
    type.WEAPON_USAGE_PERMISSION, cond.TEAM_ECHELON_BASE, weapons.ASR_416, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MUZZLE_SNR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.MAGAZINE_SNR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.TEAM_ECHELON_BASE, weapon_attachements.SCOPES_TARS101, True,

    type.SETTING, cond.TEAM_ECHELON_UPGRADES_I_START+0, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.TEAM_ECHELON_UPGRADES_I_START+0, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_ALWAYS,

    # ECHELON COUNTERMEASURE
    type.CLASS_TO_USE, cond.ECHELON_COUNTERMEASURE_BASE, None, classes.ECHELON,
    type.SETTING, cond.ECHELON_COUNTERMEASURE_BASE, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_NUMLOCK,

    type.COSMETIC, cond.ECHELON_COUNTERMEASURE_BASE, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.ECHELON_COUNTERMEASURE_BASE, cosmetic_slots.TOP, cosmetics.TOP_LUMBERJACK_SHIRT,

    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.HDG_USP_TACTICAL, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.HDG_M1911, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.DMR_MK14, True,
    type.WEAPON_BUY_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_SC_40K, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_SC_40K, True,
    type.WEAPON_BUY_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_AC_AR, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_AC_AR, True,
    type.WEAPON_BUY_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.STG_M4_SHORTY, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.STG_M4_SHORTY, True,
    type.WEAPON_BUY_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_AK74_ASSAULT, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_AK74_ASSAULT, True,
    type.WEAPON_BUY_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_TAVOR_ASSAULT, True,
    type.WEAPON_USAGE_PERMISSION, cond.ECHELON_COUNTERMEASURE_BASE, weapons.ASR_TAVOR_ASSAULT, True,


    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.ECHELON_COUNTERMEASURE_BASE, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, True,

    type.COSMETIC, cond.ECHELON_COUNTERMEASURE_UPGRADES_I_START+0, cosmetic_slots.TOP, cosmetics.TOP_HELIKON_TEX_GRID_FLEECE,
    type.COSMETIC, cond.ECHELON_COUNTERMEASURE_UPGRADES_I_START+1, cosmetic_slots.TOP, cosmetics.TOP_BODARK_COAT,

    type.SETTING, cond.ECHELON_COUNTERMEASURE_UPGRADES_I_START+2, settings.SETTING_KEY_CAN_USE_CLASS_TECHNIQUE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.ECHELON_COUNTERMEASURE_UPGRADES_I_START+2, settings.SETTING_CLASS_TECHNIQUE, setting_states.SETSTATE_ALWAYS,

    # CHANGE MUZZLE (team Echelon | Countermeasure AND CQC AND CNTR), see unlocking_conditions.MUZZLE_SWITCH_UNLOCK
    type.SETTING, cond.MUZZLE_SWITCH_UNLOCK, settings.SETTING_KEY_CAN_SWITCH_MUZZLE, setting_states.SETSTATE_KEY_USER_SPECIFIED,

    # AMMO LOSS ON RELOAD upgrade: ammo loss turned OFF, see unlocking_conditions.AMMO_LOSS_OFF_UNLOCK
    type.SETTING, cond.AMMO_LOSS_OFF_UNLOCK, settings.SETTING_AMMO_LOSS_ON_RELOAD, setting_states.SETSTATE_OFF,

    # HEAL UPGRADES, see unlocking_conditions.POLICE_SYRINGE_HEAL_UNLOCK (and the other three)
    type.SETTING, cond.POLICE_SYRINGE_HEAL_UNLOCK, settings.SETTING_SPRINGES_HEAL_INJURIES, setting_states.SETSTATE_ON,
    type.SETTING, cond.TEAM_ECHELON_ORIGINAL_REGEN_UNLOCK, settings.SETTING_HEALTH_REGENERATION, setting_states.SETSTATE_ORIGINAL,
    type.SETTING, cond.COUNTERMEASURE_PARTIAL_REGEN_UNLOCK, settings.SETTING_HEALTH_REGENERATION, setting_states.SETSTATE_PARTIAL,
    type.SETTING, cond.REBELLION_PARTIAL_REGEN_UNLOCK, settings.SETTING_HEALTH_REGENERATION, setting_states.SETSTATE_PARTIAL,

    # Government agency
    type.CLASS_TO_USE, cond.GOVERNMENT_AGENCY_BASE, None, classes.SHARPSHOOTER,
    type.COSMETIC, cond.GOVERNMENT_AGENCY_BASE, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.GOVERNMENT_AGENCY_BASE, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_ACH_HELMET,
    type.COSMETIC, cond.GOVERNMENT_AGENCY_BASE, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    
    type.WEAPON_USAGE_PERMISSION, cond.GOVERNMENT_AGENCY_BASE, weapons.DMR_AUG_SCOUT, True,

    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.GOVERNMENT_AGENCY_BASE, weapon_attachements.MUZZLE_DMR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.GOVERNMENT_AGENCY_BASE, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.GOVERNMENT_AGENCY_BASE, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.GOVERNMENT_AGENCY_BASE, weapon_attachements.SCOPES_TA31H_SIGHT, True,

    # MLK (Mercyless Killer): the world gets harder, level by level (keep these as the LAST rows)
    type.SETTING, cond.MLK_WORLD_LVL_1, settings.SETTING_WORLDPARAMS_HELICOPTER_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.MLK_WORLD_LVL_2, settings.SETTING_WORLDPARAMS_AZRAEL_PATROULS_ARE_ACTIVE, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.MLK_WORLD_LVL_3, settings.SETTING_WORLDPARAMS_ENEMY_DRONES_ARE_PRESENT, setting_states.SETSTATE_ACTIVE,
    type.SETTING, cond.MLK_WORLD_LVL_4, settings.SETTING_WORLDPARAMS_OPERATION_AMBER_SKY_IS_ACTIVE, setting_states.SETSTATE_ACTIVE,

    # SQUAD: SHADOW CELL (not poor like the old teams, specialised in staying anonymous)
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_REBEL_BALLISTIC_MASK,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.VESTS, cosmetics.VESTS_BLACKHAWK_STRIKE_VEST,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.HANDS, cosmetics.HANDS_HARD_SHELL_GLOVES,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.PANTS, cosmetics.PANTS_SENTINEL_COMBAT_PANTS,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.SQUAD_SHADOW_CELL, cosmetic_slots.TOP, cosmetics.TOP_HELIKON_TEX_GRID_FLEECE,
    type.CLASS_TO_USE, cond.SQUAD_SHADOW_CELL, None, classes.SHARPSHOOTER,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.HDG_USP_TACTICAL, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.SMG_MP5, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.SNR_L115A3, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.DMR_SCORPIO_SCOUT_QUIET, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.HDG_USP_TACTICAL, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.SMG_MP5, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.SNR_L115A3, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.DMR_MK14, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SHADOW_CELL, weapons.DMR_SCORPIO_SCOUT_QUIET, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_SNR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_SMG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_SNR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MUZZLE_DMR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MAGAZINE_SNR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.SCOPES_TARS101, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.SCOPES_TA31H_SIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SHADOW_CELL, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, items.BANDAGE, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, items.SYRINGE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, items.FLASHBANG, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SHADOW_CELL, items.DIV_LURE, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_SHADOW_CELL, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, True,
    type.SETTING, cond.SQUAD_SHADOW_CELL, settings.SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    # SQUAD: GHOST COURIERS (not poor like the old teams, specialised in staying anonymous)
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_BEANIE,
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.VESTS, cosmetics.VESTS_BODARK_CHEST_RIG,
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.HANDS, cosmetics.HANDS_CIVILIAN_WORK_GLOVES,
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.PANTS, cosmetics.PANTS_CARGO_PANTS,
    type.COSMETIC, cond.SQUAD_GHOST_COURIERS, cosmetic_slots.TOP, cosmetics.TOP_LUMBERJACK_SHIRT,
    type.CLASS_TO_USE, cond.SQUAD_GHOST_COURIERS, None, classes.PATHFINDER,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.HDG_PX4, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.SMG_MP7, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.ASR_G36C, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.ASR_AK74, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.HDG_PX4, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.SMG_MP7, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.ASR_G36C, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_GHOST_COURIERS, weapons.ASR_AK74, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_SMG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MUZZLE_ASR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.SCOPES_BUILT_IN_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_GHOST_COURIERS, weapon_attachements.SCOPES_COMPM4_SIGHT, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, items.BANDAGE, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, items.SYRINGE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, items.FLASHBANG, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_GHOST_COURIERS, items.DIV_LURE, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_GHOST_COURIERS, vehicles.FOUR_WHEELS_LANDSCAPE_STANDARD, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_GHOST_COURIERS, vehicles.FOUR_WHEELS_BOSON_STANDARD, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_GHOST_COURIERS, vehicles.TWO_WHEELS_TRAIL_TX, True,
    type.SETTING, cond.SQUAD_GHOST_COURIERS, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SQUAD_GHOST_COURIERS, settings.SETTING_GARAGE_AT_BIWOUAC, setting_states.SETSTATE_ALL,
    # SQUAD: SILENT ARCHIVE (not poor like the old teams, specialised in staying anonymous)
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_FIELD_CAP,
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.VESTS, cosmetics.VESTS_DUAL_HARNESS_VEST,
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.HANDS, cosmetics.HANDS_SOFT_GLOVES,
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.PANTS, cosmetics.PANTS_CHINOS,
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.BACKPACK, cosmetics.BACKPACK_FIXITS_PACK,
    type.SETTING, cond.SQUAD_SILENT_ARCHIVE, settings.SETTING_MAIN_WEAPONSLOTS, setting_states.SETSTATE_2,   # the backpack carries a second main weapon
    type.COSMETIC, cond.SQUAD_SILENT_ARCHIVE, cosmetic_slots.TOP, cosmetics.TOP_BODARK_COAT,
    type.CLASS_TO_USE, cond.SQUAD_SILENT_ARCHIVE, None, classes.ENGINEER,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.HDG_5P7_USG, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.SMG_MP7, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.ASR_ACR, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.HDG_5P7_USG, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.SMG_MP7, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.ASR_ACR, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, weapons.DMR_FRF2, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_DMR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_SMG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_ASR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MUZZLE_DMR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.MAGAZINE_DMR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.SCOPES_SLX5_SIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_SILENT_ARCHIVE, weapon_attachements.SCOPES_COMPM4_SIGHT, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.BANDAGE, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.SYRINGE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.BREACH_TORCH, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.MINE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.EMP_GRENADE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.EMP_GRENADE_MK2, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_SILENT_ARCHIVE, items.SYNC_SHOT_DRONE, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_SILENT_ARCHIVE, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, True,
    type.SETTING, cond.SQUAD_SILENT_ARCHIVE, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SQUAD_SILENT_ARCHIVE, settings.SETTING_MINIMAP, setting_states.SETSTATE_DYNAMIC,
    # SQUAD: NIGHT HARVEST (not poor like the old teams, specialised in staying anonymous)
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.HEAD_PROTECTION, cosmetics.HEAD_PROTECTION_SURVIVOR_BANDANA,
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.HEAD_PROTECTION_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.VESTS, cosmetics.VESTS_LOW_PROFILE_CHEST_RIG,
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.TOP_COLOR, cosmetics.CLOTHING_COLOR_BLACK,
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.TOP, cosmetics.TOP_GORKA_4_JACKET,
    type.COSMETIC, cond.SQUAD_NIGHT_HARVEST, cosmetic_slots.GLASSES, cosmetics.GLASSES_BALLISTIC_GOGGLES,
    type.SETTING, cond.SQUAD_NIGHT_HARVEST, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC,
    type.CLASS_TO_USE, cond.SQUAD_NIGHT_HARVEST, None, classes.ECHELON,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.HDG_P227_SURVIVAL, False,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.HDG_C_SFP, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.SMG_VECTOR, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.ASR_416_SHORTY, True,
    type.WEAPON_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.STG_M4_SHORTY, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.HDG_C_SFP, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.SMG_VECTOR, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.ASR_416_SHORTY, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.STG_M4_SHORTY, True,
    type.WEAPON_USAGE_PERMISSION, cond.SQUAD_NIGHT_HARVEST, weapons.ASR_AK12, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_HDG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_SMG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_ASR_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_STG_STANDARD_MUZZLE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_HDG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_SMG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_ASR_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MUZZLE_STG_SUPPRESSOR, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MAGAZINE_HDG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MAGAZINE_SMG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MAGAZINE_ASR_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.MAGAZINE_STG_STANDARD_MAGAZINE, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.SCOPES_FOLDING_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.SCOPES_BUILT_IN_IRONSIGHT, True,
    type.WEAPON_ATTACHEMENT_PERSMISSON, cond.SQUAD_NIGHT_HARVEST, weapon_attachements.SCOPES_COMPM4_SIGHT, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, items.BANDAGE, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, items.SYRINGE_MK1, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, items.FLASHBANG, True,
    type.ITEM_BUY_PERMISSION, cond.SQUAD_NIGHT_HARVEST, items.FRAG_GRENADE_MK1, True,
    type.VEHICLE_TO_SPAWN, cond.SQUAD_NIGHT_HARVEST, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, True,
    type.SETTING, cond.SQUAD_NIGHT_HARVEST, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_USER_SPECIFIED,
    type.SETTING, cond.SQUAD_NIGHT_HARVEST, settings.SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE, setting_states.SETSTATE_KEY_USER_SPECIFIED,
]

# ---------------------------------------------------------------------------------------------------------------
# SQUAD PROGRESSION (stage I/II/III after 10/20/35 survived reports in the same squad, see SQUAD_STAGE_REPORTS)
# The squads slowly adapt to the island: more gear, more camouflage, stronger weapons, a fitter body.
# ---------------------------------------------------------------------------------------------------------------
def _squad_progression_rows():
    C = cosmetics
    S = cosmetic_slots
    W = weapons
    A = weapon_attachements
    rows = []

    def add(t, c, k, v):
        rows.extend([t, c, k, v])

    # --- base loadouts of the exile squads (Salt Wardens, Driftwood Cell) ---
    base = {
        cond.SQUAD_SALT_WARDENS: (
            [(S.HEAD_PROTECTION, C.HEAD_PROTECTION_BOONIE_GENERIC), (S.HEAD_PROTECTION_COLOR, C.CLOTHING_COLOR_TAN),
             (S.VESTS, C.VESTS_COYOTE_CHEST_RIG), (S.TOP_COLOR, C.CLOTHING_COLOR_BROWN), (S.TOP, C.TOP_LUMBERJACK_SHIRT),
             (S.GLASSES, C.GLASSES_BALLISTIC_GOGGLES)],
            [W.HDG_P227_SURVIVAL, W.ASR_AK74]),
        cond.SQUAD_DRIFTWOOD_CELL: (
            [(S.HEAD_PROTECTION, C.HEAD_PROTECTION_FIELD_CAP), (S.HEAD_PROTECTION_COLOR, C.CLOTHING_COLOR_OLIVE_GREEN),
             (S.VESTS, C.VESTS_LIGHT_CHEST_RIG), (S.TOP_COLOR, C.CLOTHING_COLOR_OLIVE_GREEN), (S.TOP, C.TOP_FIXITS_SHIRT),
             (S.GLASSES, C.GLASSES_BALLISTIC_GOGGLES)],
            [W.LMG_MK48_COMPACT, W.ASR_AK74]),
    }
    for c, (cos, weps) in base.items():
        for slot, val in cos:
            add(type.COSMETIC, c, slot, val)
        add(type.SETTING, c, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC)  # goggles -> mission reminder
        add(type.CLASS_TO_USE, c, None, classes.ECHELON)
        add(type.WEAPON_USAGE_PERMISSION, c, W.HDG_P227_SURVIVAL, False)
        for w in weps:
            add(type.WEAPON_BUY_PERMISSION, c, w, True)
            add(type.WEAPON_USAGE_PERMISSION, c, w, True)
        for a in _weapon_attachment_ids(weps):
            add(type.WEAPON_ATTACHEMENT_PERSMISSON, c, a, True)
        for it in (items.BANDAGE, items.SYRINGE_MK1, items.FLASHBANG, items.FRAG_GRENADE_MK1):
            add(type.ITEM_BUY_PERMISSION, c, it, True)
        add(type.VEHICLE_TO_SPAWN, c, vehicles.FOUR_WHEELS_PATH_WATCHER_STANDARD, True)
        add(type.SETTING, c, settings.SETTING_KEY_CAN_USE_DRONE, setting_states.SETSTATE_KEY_USER_SPECIFIED)
        add(type.SETTING, c, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_USER_SPECIFIED)
        add(type.SETTING, c, settings.SETTING_KEY_CAN_USE_OPTICAL_CAMOUFLAGE, setting_states.SETSTATE_KEY_USER_SPECIFIED)
        add(type.SETTING, c, settings.SETTING_MINIMAP, setting_states.SETSTATE_DYNAMIC)

    # --- weapons per squad and stage (stage III: the strongest ones also need the score gate) ---
    GATED = {W.SNR_TAC50, W.SNR_VSK_50, W.DMR_SCORPIO_SCOUT, W.ASR_ARX200, W.DMR_G28_SCOUT, W.HDG_MK_23, W.SNR_L115A3,
             W.DMR_FRF2, W.STG_KSG12, W.DMR_G28_WILDERNESS, W.DMR_MK14_ASSAULT_BROWN, W.HDG_C_SFP}
    WEAPONS = {
        0: ([W.SMG_SN_9MM, W.HDG_STAINLESS_EXTENDED_P45], [W.DMR_MK14, W.SNR_SCORPIO], [W.DMR_SCORPIO_SCOUT, W.SNR_TAC50, W.SNR_VSK_50]),
        1: ([W.ASR_AK47, W.SMG_UMP, W.HDG_5P7_USG], [W.ASR_FAL, W.ASR_MDR, W.HDG_M1911], [W.ASR_ARX200, W.DMR_G28_SCOUT, W.HDG_MK_23]),
        2: ([W.SMG_SCORPION_EVO3_TACTICAL, W.DMR_AK74_SCOUT], [W.ASR_ACR_ASSAULT, W.ASR_ARX200, W.DMR_MK14],
            [W.DMR_G28_WILDERNESS, W.DMR_MK14_ASSAULT_BROWN, W.HDG_C_SFP]),
        3: ([W.SMG_VECTOR_SHORTY, W.SMG_HONEY_BADGER], [W.ASR_MK17_SHORTY, W.HDG_MK_23, W.STG_SASG12],
            [W.ASR_MK17_ASSAULT, W.HDG_DESERT_EAGLE, W.STG_KSG12]),
        4: ([W.LMG_MK48, W.ASR_AK47], [W.ASR_AK74_ASSAULT, W.DMR_G28_WILDERNESS], [W.SNR_L115A3, W.STG_SASG12]),
        5: ([W.LMG_MK48_COMPACT, W.LMG_6P41, W.ASR_SR_3M], [W.LMG_MG121, W.ASR_SILVER_STAKE, W.DMR_G28_SCOUT],
            [W.DMR_FRF2, W.STG_RU12SG_ASSAULT]),
    }
    for sq, stages in WEAPONS.items():
        for st, weps in enumerate(stages, start=1):
            stage_c = cond.squad_stage(sq, st)
            for w in weps:
                c = cond.squad_gate(sq) if w in GATED else stage_c
                add(type.WEAPON_BUY_PERMISSION, c, w, True)
                add(type.WEAPON_USAGE_PERMISSION, c, w, True)
            # attachments for the weapon types of this stage (always the stage condition, the gated weapons are useless without it anyway)
            for a in _weapon_attachment_ids(weps):
                add(type.WEAPON_ATTACHEMENT_PERSMISSON, stage_c, a, True)

    # --- cosmetics per squad and stage ---
    CB = C.CLOTHING_COLOR_BLACK; CO = C.CLOTHING_COLOR_OLIVE_GREEN; CT = C.CLOTHING_COLOR_TAN
    CBR = C.CLOTHING_COLOR_BROWN; CC = C.CLOTHING_COLOR_COYOTE_BROWN; CG = C.CLOTHING_COLOR_GREY
    PACK = C.BACKPACK_FIXITS_PACK
    COSMETICS = {
        0: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CB), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_PAINT_A)],
            [(S.PANTS, C.PANTS_GHOST_GHILLIE_PANTS), (S.PANTS_COLOR, CO), (S.TOP_COLOR, CBR)],
            [(S.PANTS, C.PANTS_TREE_LEAVES_GHILLIE_PANTS), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_FINGER_PAINT_A), (S.BACKPACK_COLOR, CO)]),
        1: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CT)],
            [(S.PANTS, C.PANTS_FOREST_TACTICAL_PANTS), (S.TOP_COLOR, CO)],
            [(S.BACKPACK_COLOR, CO), (S.PANTS, C.PANTS_ARMORED_FOREST_TACTICAL_PANTS), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_FINGER_PAINT_B)]),
        2: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CG)],
            [(S.TOP_COLOR, CC), (S.PANTS_COLOR, CBR)],
            [(S.HEAD_PROTECTION, C.HEAD_PROTECTION_REBEL_BALLISTIC_MASK), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_PAINT_B)]),
        3: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CB)],
            [(S.FACIAL_PAINT, C.FACIAL_PAINT_BLACK_PAINT_A), (S.PANTS_COLOR, CB)],
            [(S.PANTS, C.PANTS_FOREST_TACTICAL_PANTS), (S.PANTS_COLOR, CB), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_FINGER_PAINT_C)]),
        4: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CBR)],
            [(S.TOP_COLOR, CT), (S.PANTS_COLOR, CC)],
            [(S.PANTS, C.PANTS_TREE_LEAVES_GHILLIE_PANTS), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_FINGER_PAINT_D)]),
        5: ([(S.BACKPACK, PACK), (S.BACKPACK_COLOR, CO)],
            [(S.BACKPACK_COLOR, CG), (S.TOP_COLOR, CO), (S.PANTS, C.PANTS_FOURTH_ECHELON_PANTS)],
            [(S.PANTS, C.PANTS_GHOST_GHILLIE_PANTS), (S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_PAINT_C)]),
    }
    for sq, stages in COSMETICS.items():
        for st, cos in enumerate(stages, start=1):
            for slot, val in cos:
                add(type.COSMETIC, cond.squad_stage(sq, st), slot, val)

    # --- glasses linked to the night-vision key (eyes adapt to the dark); Night Harvest already has both ---
    for sq in (0, 1, 2, 4, 5):
        c = cond.squad_stage(sq, 2)
        add(type.COSMETIC, c, S.GLASSES, C.GLASSES_BALLISTIC_GOGGLES)
        add(type.SETTING, c, settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC)
        add(type.SETTING, c, settings.SETTING_KEY_CAN_USE_NIGHTVISION, setting_states.SETSTATE_KEY_USER_SPECIFIED)
    add(type.COSMETIC, cond.squad_stage(3, 3), S.GLASSES, C.GLASSES_GOGGLES_ACH_CROSS_COM)
    add(type.SETTING, cond.squad_stage(3, 3), settings.SETTING_REMINDER, setting_states.SETSTATE_DYNAMIC)

    # --- body adapts (all squads) ---
    SS = setting_states
    s1, s2, s3 = cond.SQUAD_ANY_STAGE_1, cond.SQUAD_ANY_STAGE_2, cond.SQUAD_ANY_STAGE_3
    add(type.SETTING, s2, settings.SETTING_HEALTH_REGENERATION, SS.SETSTATE_PARTIAL)
    add(type.SETTING, s3, settings.SETTING_HEALTH_REGENERATION, SS.SETSTATE_ORIGINAL)
    add(type.SETTING, s2, settings.SETTING_BANDAGE_QUANTITY, SS.SETSTATE_SEVERAL)
    add(type.SETTING, s3, settings.SETTING_BANDAGE_QUANTITY, SS.SETSTATE_MANY)
    add(type.SETTING, s2, settings.SETTING_STAMINA_CONSUMPTION, SS.SETSTATE_REGULAR)
    add(type.SETTING, s3, settings.SETTING_STAMINA_CONSUMPTION, SS.SETSTATE_REDUCED)
    add(type.SETTING, s3, settings.SETTING_DARKEST_NIGHT, SS.SETSTATE_OFF)
    add(type.SETTING, cond.squad_stage(3, 2), settings.SETTING_DARKEST_NIGHT, SS.SETSTATE_OFF)   # Night Harvest sees in the dark earlier
    # stage II: the team members adapt to the look -> teammates menu
    add(type.SETTING, s2, settings.SETTING_TEAMMATES_SYNC_SHOT_WEAPON_DISPLAY, SS.SETSTATE_ON)
    add(type.SETTING, s2, settings.SETTING_KEY_CAN_MARK_SYNCSHOT, SS.SETSTATE_KEY_USER_SPECIFIED)
    add(type.SETTING, s2, settings.SETTING_COOP_AND_SYNC_SHOT_MODULES, SS.SETSTATE_DYNAMIC)
    # special abilities: TCH earned in the squad phase
    add(type.SETTING, cond.SQUAD_SPECIAL_ABILITIES_UNLOCK, settings.SETTING_TEAMMATES_SPECIAL_ABILITIES, SS.SETSTATE_ON)
    # stage III: the island stops going easy on them, and the rule says so
    add(type.SETTING, s3, settings.SETTING_DIFFICULTY_ENEMIES, SS.SETSTATE_ADVANCED)
    add(type.RULE_IN_TEXT, s3, 12, "[DIFFICULTY - ENEMIES] is now ADVANCED. Set it in the options and keep it that way")

    # --- generated squads: small automatic scheme ---
    add(type.COSMETIC, cond.SQUAD_GEN_STAGE_2, S.FACIAL_PAINT, C.FACIAL_PAINT_CAMO_PAINT_A)
    add(type.COSMETIC, cond.SQUAD_GEN_STAGE_3, S.PANTS, C.PANTS_GHOST_GHILLIE_PANTS)
    return rows


def _weapon_attachment_ids(weps):
    A = weapon_attachements
    kinds = []
    for w in weps:
        name = [n for n in dir(weapons) if getattr(weapons, n) == w and n.isupper() and "_" in n][0]
        k = name.split("_")[0]
        if k not in kinds:
            kinds.append(k)
    ids = []
    for k in kinds:
        ids.append(getattr(A, f"MUZZLE_{k}_STANDARD_MUZZLE"))
        if k != "LMG":   # there is no LMG suppressor
            ids.append(getattr(A, f"MUZZLE_{k}_SUPPRESSOR"))
        ids.append(getattr(A, f"MAGAZINE_{k}_STANDARD_MAGAZINE"))
    ids += [A.SCOPES_FOLDING_IRONSIGHT, A.SCOPES_BUILT_IN_IRONSIGHT, A.SCOPES_COMPM4_SIGHT, A.SCOPES_SLX5_SIGHT]
    return ids


data += _squad_progression_rows()
del _squad_progression_rows, _weapon_attachment_ids
