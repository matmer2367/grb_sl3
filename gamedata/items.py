from . import item_types

BREACH_TORCH = 1
SYRINGE_MK1 = 2
DIV_LURE = 3
FLASHBANG = 4
EMP_GRENADE_MK1 = 5
SYNC_SHOT_DRONE = 6
ROCKET_LAUNCHER = 7
FRAG_GRENADE_MK1 = 8
MINE_MK1 = 9
C4_CHARGE_MK1 = 10
SYRINGE_MK2 = 11
C4_CHARGE_MK2 = 12
FRAG_GRENADE_MK2 = 13
MINE_MK2 = 14
INTEL_GRENADE = 15
BANDAGE = 16
EMP_GRENADE_MK2 = 17
EMP_GRENADE_MK3 = 18

C_NAME = 0
C_TYPE = 1
C_SELL_SCOREPOINTS = 2

R_LENGTH = C_SELL_SCOREPOINTS+1

data = [
    "breach torch", item_types.GADGED, "CNTR:23,TCH:10",
    "syringe mk.1", item_types.GADGED, "MED:30",
    "div lure", item_types.GADGED, "CNTR:10,CL:15",
    "flashbang", item_types.GADGED, "CNTR:23",
    "emp grenade mk.1", item_types.GADGED, "TCH:50",
    "sync shot drone", item_types.GADGED, "TCH:150",
    "rocket launcher", item_types.GADGED, "CNTR:50,TCH:10",
    "frag grenade mk.1", item_types.GADGED, "CNTR:20",
    "mine mk.1", item_types.GADGED, "CNTR:23",
    "c4 charge mk.1", item_types.GADGED, "CNTR:50",
    "syringe mk.2", item_types.GADGED, "MED:50",
    "c4 charge mk.2", item_types.GADGED, "CNTR:150",
    "frag grenade mk.2", item_types.GADGED, "CNTR:40",
    "mine mk.2", item_types.GADGED, "CNTR:50",
    "intel grenade", item_types.GADGED, "CNTR:13,TCH:75",
    "bandage", item_types.GADGED, "MED:40",
    "emp grenade mk.2", item_types.GADGED, "TCH:50",
    "emp grenade mk.3", item_types.GADGED, "TCH:150",

    "Integrated Chipset", item_types.RESSOURCE, "TCH:25",
    "Inductive Battery", item_types.RESSOURCE, "TCH:50",
    "Optical Lens", item_types.RESSOURCE, "TCH:100",
    "Electronic Sensor", item_types.RESSOURCE, "TCH:75",
    "Explosive Device", item_types.RESSOURCE, "CNTR:60",
    "Daemon Microchip", item_types.RESSOURCE, "TCH:75",
    "Carbon Armor Plate", item_types.RESSOURCE, "CNTR:75",
    "Embedded AI Core", item_types.RESSOURCE, "TCH:600",
    "Standard Weapon Parts", item_types.RESSOURCE, "CNTR:50",
    "Improved Weapon Parts", item_types.RESSOURCE, "CNTR:70",
    "Advanced Weapon Parts", item_types.RESSOURCE, "CNTR:100",
    "High End Weapon Parts", item_types.RESSOURCE, "CNTR:150",
    "Elite End Weapon Parts", item_types.RESSOURCE, "CNTR:190",
    "Standard Gear Parts", item_types.RESSOURCE, "CNTR:10,CL:50",
    "Improved Gear Parts", item_types.RESSOURCE, "CNTR:30,CL:80",
    "Advanced Gear Parts", item_types.RESSOURCE, "CNTR:50,CL:120",
    "High End Gear Parts", item_types.RESSOURCE, "CNTR:60,CL:160",
    "Elite Gear Parts", item_types.RESSOURCE, "CNTR:90,CL:200",
    "Salpeter", item_types.RESSOURCE, "CNTR:190",
    "Metal parts", item_types.RESSOURCE, "CNTR:15",
    "Colombian Flax", item_types.RESSOURCE, "MED:20",
    "Austral Pine", item_types.RESSOURCE, "CNTR:5,CL:10",
    "Dead Star", item_types.RESSOURCE, "MED:20,CL:10",
    "Blue Tear", item_types.RESSOURCE, "MED:20,CL:10",
    "Alianth", item_types.RESSOURCE, "MED:20,CL:10",
    "Winter Stella", item_types.RESSOURCE, "MED:20,CL:10",
    "Calvatia", item_types.RESSOURCE, "MED:20,CL:10",
    "Nenuphar seed", item_types.RESSOURCE, "MED:20,CL:10",
    "Rosales", item_types.RESSOURCE, "MED:20,CL:10",
    "Pineapple", item_types.RESSOURCE, "MED:20",
    "Coconut", item_types.RESSOURCE, "MED:20",
    "Banana", item_types.RESSOURCE, "MED:20",
    "Watermelon", item_types.RESSOURCE, "MED:20",
    "Breadfruit", item_types.RESSOURCE, "MED:20",
    "Red Pod Fruit", item_types.RESSOURCE, "MED:20",
    "Wild Tomato", item_types.RESSOURCE, "MED:20",
    "Cassava", item_types.RESSOURCE, "MED:20",
    "Ginseng", item_types.RESSOURCE, "MED:20",
    "Pomegrenade Fruit", item_types.RESSOURCE, "MED:20",
    "Kiwi", item_types.RESSOURCE, "MED:20",
    "Cacao", item_types.RESSOURCE, "MED:20"
]