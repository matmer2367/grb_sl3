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
    "Breach torch", item_types.GADGED, "CNTR:34,TCH:15",
    "Syringe mk.1", item_types.GADGED, "MED:45",
    "Div lure", item_types.GADGED, "CNTR:15,CL:22",
    "Flashbang", item_types.GADGED, "CNTR:34",
    "Emp grenade mk.1", item_types.GADGED, "TCH:75",
    "Sync shot drone", item_types.GADGED, "TCH:225",
    "Rocket launcher", item_types.GADGED, "CNTR:75,TCH:15",
    "Frag grenade mk.1", item_types.GADGED, "CNTR:30",
    "Mine mk.1", item_types.GADGED, "CNTR:34",
    "C4 charge mk.1", item_types.GADGED, "CNTR:75",
    "Syringe mk.2", item_types.GADGED, "MED:75",
    "C4 charge mk.2", item_types.GADGED, "CNTR:225",
    "Frag grenade mk.2", item_types.GADGED, "CNTR:60",
    "Mine mk.2", item_types.GADGED, "CNTR:75",
    "Intel grenade", item_types.GADGED, "CNTR:20,TCH:112",
    "Bandage", item_types.GADGED, "MED:60",
    "Emp grenade mk.2", item_types.GADGED, "TCH:75",
    "Emp grenade mk.3", item_types.GADGED, "TCH:225",

    "Low-Power Microchip", item_types.RESSOURCE, "TCH:38",
    "Integrated Chipset", item_types.RESSOURCE, "TCH:38",
    "Inductive Battery", item_types.RESSOURCE, "TCH:75",
    "Optical Lens", item_types.RESSOURCE, "TCH:150",
    "Electronic Sensor", item_types.RESSOURCE, "TCH:112",
    "Explosive Device", item_types.RESSOURCE, "CNTR:90",
    "Behemoth Microchip", item_types.RESSOURCE, "TCH:82",
    "Daemon Microchip", item_types.RESSOURCE, "TCH:112",
    "Carbon Armor Plate", item_types.RESSOURCE, "CNTR:112",
    "Reactive Armor Plate", item_types.RESSOURCE, "CNTR:188",
    "Embedded AI Core", item_types.RESSOURCE, "TCH:900",
    "Dedicated AI Core", item_types.RESSOURCE, "TCH:2625",
    "Aluminium Armor Plate", item_types.RESSOURCE, "CNTR:750",
    "Standard Weapon Parts", item_types.RESSOURCE, "CNTR:75",
    "Improved Weapon Parts", item_types.RESSOURCE, "CNTR:105",
    "Advanced Weapon Parts", item_types.RESSOURCE, "CNTR:150",
    "High End Weapon Parts", item_types.RESSOURCE, "CNTR:225",
    "Elite Weapon Parts", item_types.RESSOURCE, "CNTR:285",
    "Standard Gear Parts", item_types.RESSOURCE, "CNTR:15,CL:75",
    "Improved Gear Parts", item_types.RESSOURCE, "CNTR:45,CL:120",
    "Advanced Gear Parts", item_types.RESSOURCE, "CNTR:75,CL:180",
    "High End Gear Parts", item_types.RESSOURCE, "CNTR:90,CL:240",
    "Elite Gear Parts", item_types.RESSOURCE, "CNTR:135,CL:300",
    "Saltpeter", item_types.RESSOURCE, "CNTR:285",
    "Metal parts", item_types.RESSOURCE, "CNTR:22",
    "Columbian Flax", item_types.RESSOURCE, "MED:30",
    "Austral Pine", item_types.RESSOURCE, "CNTR:8,CL:15",
    "Dead Star", item_types.RESSOURCE, "MED:30,CL:15",
    "Blue Tear", item_types.RESSOURCE, "MED:30,CL:15",
    "Alianth", item_types.RESSOURCE, "MED:30,CL:15",
    "Sea Cucumber", item_types.RESSOURCE, "MED:30,CL:75",
    "Sea Urchin", item_types.RESSOURCE, "MED:30,CL:75",
    "Guso", item_types.RESSOURCE, "CL:30",
    "Winter Stella", item_types.RESSOURCE, "MED:30,CL:15",
    "Calvatia", item_types.RESSOURCE, "MED:30,CL:15",
    "Nenuphar seed", item_types.RESSOURCE, "MED:30,CL:15",
    "Rosales", item_types.RESSOURCE, "MED:30,CL:15",
    "Pineapple", item_types.RESSOURCE, "MED:30",
    "Coconut", item_types.RESSOURCE, "MED:30",
    "Banana", item_types.RESSOURCE, "MED:30",
    "Watermelon", item_types.RESSOURCE, "MED:30",
    "Breadfruit", item_types.RESSOURCE, "MED:30",
    "Red Pod Fruit", item_types.RESSOURCE, "MED:30",
    "Wild Tomato", item_types.RESSOURCE, "MED:30",
    "Cassava", item_types.RESSOURCE, "MED:30",
    "Ginseng", item_types.RESSOURCE, "MED:30",
    "Pomegrenade Fruit", item_types.RESSOURCE, "MED:30",
    "Kiwi", item_types.RESSOURCE, "MED:30",
    "Cacao", item_types.RESSOURCE, "MED:30",
    "Sugar root", item_types.RESSOURCE, "MED:30",
    "Termites", item_types.RESSOURCE, "MED:30",
    "Aloe Vera", item_types.RESSOURCE, "MED:30,CL:60",
    "Honey", item_types.RESSOURCE, "MED:45",
    "Prickly Pear Cactus", item_types.RESSOURCE, "MED:30",
    "Gold Nugget", item_types.RESSOURCE, "CNTR:375",
    "Blue Lotus", item_types.RESSOURCE, "MED:60",
    "Yerba Mate", item_types.RESSOURCE, "MED:30,CL:15",
    "Shellfish", item_types.RESSOURCE, "MED:30",
    "Animal Protein", item_types.RESSOURCE, "MED:30",
    "Obsidian", item_types.RESSOURCE, "CNTR:285",
    "Pepper", item_types.RESSOURCE, "MED:60",
    "Draba", item_types.RESSOURCE, "MED:30",
    "Goji Berries", item_types.RESSOURCE, "MED:60",
    "Wild Strawberry", item_types.RESSOURCE, "MED:30",
    "Blueberry", item_types.RESSOURCE, "MED:30",
    "Pumpkin", item_types.RESSOURCE, "MED:30",
    "Kelp", item_types.RESSOURCE, "MED:30",
    "Albatross Eggs", item_types.RESSOURCE, "MED:30",
    "Rata", item_types.RESSOURCE, "MED:60",
    "Freshwater Mussel", item_types.RESSOURCE, "MED:45",
    "Wild Lupine", item_types.RESSOURCE, "MED:30",
    "Sniper Parts", item_types.RESSOURCE, "CNTR:75",
    "DMR Parts", item_types.RESSOURCE, "CNTR:75",
    "Assault Rifle Parts", item_types.RESSOURCE, "CNTR:75",
    "LMG Parts", item_types.RESSOURCE, "CNTR:75",
    "Launcher Parts", item_types.RESSOURCE, "CNTR:75",
    "Handgun Parts", item_types.RESSOURCE, "CNTR:75",
    "Shotgun Parts", item_types.RESSOURCE, "CNTR:75",
    "SMG Parts", item_types.RESSOURCE, "CNTR:75",
]