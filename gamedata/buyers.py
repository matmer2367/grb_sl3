from . import weapon_types

# Buyers of the stock market. Category keys: "W<weapon type id>" for weapons, the main score code of an item for items.
# base: general price factor, cat: factor per category (default_cat for everything else).
# good: buyer is a good deed (LB bonus), otherwise an evil one (BR bonus).
C_NAME = 0
C_TEXT = 1
C_GOOD = 2
C_BASE = 3
C_CAT = 4
C_DEFAULT_CAT = 5
R_LENGTH = C_DEFAULT_CAT+1

MORAL_SURCHARGE = 0.10   # share of the sale value that is credited additionally as LB / BR

data = [
    "Skell Technology", "Technology branch: pays well for tech parts and precision weapons.", False, 1.0,
    {"TCH": 1.3, "W%d" % weapon_types.SMG: 1.2, "W%d" % weapon_types.SNR: 1.25, "W%d" % weapon_types.DMR: 1.2}, 0.85,

    "Sentinel Corp", "The army behind Skell: wants combat supplies and heavy weapons.", False, 1.0,
    {"CNTR": 1.3, "W%d" % weapon_types.ASR: 1.2, "W%d" % weapon_types.LMG: 1.25, "W%d" % weapon_types.STG: 1.2, "W%d" % weapon_types.GRL: 1.2}, 0.85,

    "Haven Relief", "Aid network for civilians, needs medicine and supplies.", True, 0.8,
    {"MED": 1.4, "CL": 1.15}, 0.8,

    "Erewhon Free Market", "Civilian market, tools and handguns for self defence.", True, 0.85,
    {"CL": 1.2, "CNTR": 1.0, "W%d" % weapon_types.HDG: 1.3, "W%d" % weapon_types.SMG: 1.0}, 0.75,

    "Auroa Farmers' Co-op", "Farmers who need spare parts and a way to defend the land.", True, 0.8,
    {"CNTR": 1.1, "CL": 1.2, "W%d" % weapon_types.HDG: 1.15, "W%d" % weapon_types.DMR: 1.0}, 0.8,
]

def count() -> int:
    return data.__len__() // R_LENGTH

def name(i: int) -> str:
    return data[i*R_LENGTH+C_NAME]

def text(i: int) -> str:
    return data[i*R_LENGTH+C_TEXT]

def is_good(i: int) -> bool:
    return data[i*R_LENGTH+C_GOOD]

def category_factor(i: int, category: str) -> float:
    return data[i*R_LENGTH+C_BASE] * data[i*R_LENGTH+C_CAT].get(category, data[i*R_LENGTH+C_DEFAULT_CAT])
