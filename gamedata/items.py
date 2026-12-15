from . import item_types

BREACH_TORCH = 0
SYRINGE_MK1 = 1
DIV_LURE = 2
FLASHBANG = 3
EMP_GRENADE_MK1 = 4
SYNC_SHOT_DRONE = 5
ROCKET_LAUNCHER = 6
FRAG_GRENADE_MK1 = 7
MINE_MK1 = 8
C4_CHARGE_MK1 = 9
SYRINGE_MK2 = 10
C4_CHARGE_MK2 = 11
FRAG_GRENADE_MK2 = 12
MINE_MK2 = 13
INTEL_GRENADE = 14
BANDAGE = 15
EMP_GRENADE_MK2 = 16
EMP_GRENADE_MK3 = 17

C_NAME = 0
C_TYPE = 1
C_SELL_SCOREPOINTS = 2

R_LENGTH = C_SELL_SCOREPOINTS+1

data = [
    "Breach torch", item_types.GADGED, "CNTR:23,TCH:10",
    "Syringe mk.1", item_types.GADGED, "MED:30",
    "Div lure", item_types.GADGED, "CNTR:10,CL:15",
    "Flashbang", item_types.GADGED, "CNTR:23",
    "Emp grenade mk.1", item_types.GADGED, "TCH:50",
    "Sync shot drone", item_types.GADGED, "TCH:150",
    "Rocket launcher", item_types.GADGED, "CNTR:50,TCH:10",
    "Frag grenade mk.1", item_types.GADGED, "CNTR:20",
    "Mine mk.1", item_types.GADGED, "CNTR:23",
    "C4 charge mk.1", item_types.GADGED, "CNTR:50",
    "Syringe mk.2", item_types.GADGED, "MED:50",
    "C4 charge mk.2", item_types.GADGED, "CNTR:150",
    "Frag grenade mk.2", item_types.GADGED, "CNTR:40",
    "Mine mk.2", item_types.GADGED, "CNTR:50",
    "Intel grenade", item_types.GADGED, "CNTR:13,TCH:75",
    "Bandage", item_types.GADGED, "MED:40",
    "Emp grenade mk.2", item_types.GADGED, "TCH:50",
    "Emp grenade mk.3", item_types.GADGED, "TCH:150",

    "Low-Power Microchip", item_types.RESSOURCE, "TCH:25",
    "Integrated Chipset", item_types.RESSOURCE, "TCH:25",
    "Inductive Battery", item_types.RESSOURCE, "TCH:50",
    "Optical Lens", item_types.RESSOURCE, "TCH:100",
    "Electronic Sensor", item_types.RESSOURCE, "TCH:75",
    "Explosive Device", item_types.RESSOURCE, "CNTR:60",
    "Behemoth Microchip", item_types.RESSOURCE, "TCH:55",
    "Daemon Microchip", item_types.RESSOURCE, "TCH:75",
    "Carbon Armor Plate", item_types.RESSOURCE, "CNTR:75",
    "Reactive Armor Plate", item_types.RESSOURCE, "CNTR:125",
    "Embedded AI Core", item_types.RESSOURCE, "TCH:600",
    "Dedicated AI Core", item_types.RESSOURCE, "TCH:1750",
    "Aluminium Armor Plate", item_types.RESSOURCE, "CNTR:500",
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
    "Sea Cucumber", item_types.RESSOURCE, "MED:20,CL:50",
    "Guso", item_types.RESSOURCE, "CL:20",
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
    "Cacao", item_types.RESSOURCE, "MED:20",
    "Sugar root", item_types.RESSOURCE, "MED:20",
    "Termites", item_types.RESSOURCE, "MED:20",
    "Aloe Vera", item_types.RESSOURCE, "MED:20,CL:40",
    "Honey", item_types.RESSOURCE, "MED:30",
    "Prickly Pear Cactus", item_types.RESSOURCE, "MED:20",
    "Gold Nugget", item_types.RESSOURCE, "CNTR:250",
    "Blue Lotus", item_types.RESSOURCE, "MED:40",
]