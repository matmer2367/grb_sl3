from . import weapon_types
from . import teams

# Buyers of the stock market. Category keys: "W<weapon type id>" for weapons, the main score code of an item for items.
# base: general price factor, cat: factor per category (default_cat for everything else).
# size: base size (= starting stock price), grows with deliveries. Sold value (base value) that halves the price of one category; the bigger the company, the less a sale matters.
# good: buyer is a good deed (LB bonus), otherwise an evil one (BR bonus).
C_NAME = 0
C_TEXT = 1
C_GOOD = 2
C_BASE = 3
C_CAT = 4
C_DEFAULT_CAT = 5
C_SIZE = C_DEFAULT_CAT+1
R_LENGTH = C_SIZE+1

SATURATION_RECOVERY = 0.5   # share of the sold value that is still weighing on the price after the next report
GROWTH_PER_1000 = 0.05   # firm size growth per 1000 of paid value (demand weighted) delivered
STOCK_PRICE_SCALE = 10   # share prices are firm size x this (matches the player's income)
STOCK_WOBBLE = 0.10   # stock price fluctuation around the firm size per report
MORAL_SURCHARGE = 0.10   # share of the sale value that is credited additionally as LB / BR

# Firm lifecycle (before the raid phase): firms >= 2 are founded by others (the player gets a share as a gift), one after another, and deleted at raid start (value goes to Skell / Sentinel).
# Good firms are founded at a report number, job firms when the first of their jobs qualifies.
FOUNDING_ROUND = {2: 0, 3: 3, 4: 6}
JOB_FIRMS = {
    5: [teams.POLICE_SCOUT],   # secret outpost company of the USA (not stated publicly)
    6: [teams.REBELLION_ASSAULT, teams.SCOUT_ENGINEERS],   # cover name of the Rebellen AG
    7: [teams.TEAM_ECHELON, teams.ECHELON_COUNTERMEASURE, teams.GOVERNMENT_AGENCY],
}
JOB_FIRM_ROUND = {5: 7, 6: 9, 7: 11}   # earliest report number at which a job firm can be founded (and its jobs offered)
YOUNG_GROWTH_PER_1000 = 0.25   # young firms grow much faster per delivered value
AUTONOMOUS_FIRMS = ()   # unused: autonomy of a firm = 100 % minus the shares of the player
AUTONOMY_FACTOR = 2   # growth pressure of a young firm fades out until this multiple of the start size
SIZE_SATURATION = 4.0   # a firm approaches this multiple of its start size asymptotically (growth slows down, never infinite)
ACTIVITY_GROWTH = 0.03   # growth per report (share of the size) of Skell/Sentinel at full player activity
ACTIVITY_REF_BR = 100   # BR that counts as full activity for Skell
ACTIVITY_REF_MLK = 1000   # MLK / AS that count as full activity for Sentinel
ACTIVITY_REF_AS = 5000
WORLD_SHIFT_MIN = 0.6   # world thresholds scale with 1/firm size (Skell/Sentinel), clamped to this range
WORLD_SHIFT_MAX = 1.4
GIANT_MIN_RATIO = 0.75   # Skell/Sentinel can fall to this share of their start size, no lower
GIANT_WOBBLE = 0.08   # random swing of Skell/Sentinel per report (share of the size, up or down)
WORLD_DECAY = 0.10   # per report Skell/Sentinel lose this share of their accumulated growth (pull back towards the start size)
SHARE_PRESSURE = 0.25   # selling all shares drains this share of the firm size, buying all pushes it up the same way (scaled by the percent traded)
AUTONOMOUS_GROWTH = 0.03 # own growth per report (share of the size) of an autonomous firm
PRESSURE_DEMAND = 0.5   # extra demand of a tiny firm (fades out)
CORE_INTERESTS = 2   # young firms (>= 2) only demand their first categories; the interest widens with size
INTEREST_STEP = 0.25   # one more category per this share of growth over the start size
MANAGER_SHARE = 80   # percent of the shares of the own firm that make the employed player a manager
COMPETITION_PRICE = 0.08   # price loss of a firm per shared category (scaled by the size ratio of the competitor)
PENALTY_SHRINK = 0.02   # shrink of the own firm if a manager sells to a competitor
PENALTY_REPORTS = 2   # reports the demand of the own firm is dampened afterwards
PENALTY_DEMAND = 0.85   # demand factor of the own firm during that time
FOUNDER_SHARE = 40   # percent of a new good firm (2-4) the founding player owns at the start
OWNER_CHANCE = 0.5   # after a death: chance per small firm that the next person owns shares of it (and 40 % that he owns none at all)
NO_SHARES_CHANCE = 0.4
GIANT_MAX_SHARE = 8   # Skell/Sentinel: small minority holding only, no control; the dividend is paid in BR
GIANT_DIVIDEND_FACTOR = 8   # the giants pay a lot of BR for the few shares allowed (dividend x this)
SHARE_STAIR = 3.0   # buy price of a share rises by this factor squared with the owned part: x1 at 0 %, x1.75 at 50 %, x4 at 100 %
SHARE_SPREAD = 0.10   # selling shares pays this much less than buying costs
EVIL_TAKEOVER_FACTOR = 0.5   # evil competitors are bought by Skell half as often (always a buyout, never a raid)
TAKEOVER_BASE = 0.10  # takeover chance per report of a good firm that fully competes with Skell and is as big as TAKEOVER_SIZE_RATIO of Skell
TAKEOVER_SIZE_RATIO = 0.2   # size relative to Skell at which the popularity of a firm counts fully
RAID_MAX = 0.9   # raid share of the takeovers of tiny firms (the lore knows these firms only as brutal: raiding fits the evil)
RAID_MIN = 0.35   # raid share of big firms, they get bought more often but a raid stays the most likely single way
DRAIN_RATE = 0.15   # share of its current size a bought-out firm loses to Skell at every report
ABSORB_RATIO = 0.3   # below this share of its base size the drained firm is gone
BUYOUT_SIZE = 1000   # firm size from which the raid share is at its minimum
DIVIDEND_RATE = 0.02   # share of the stock price per 1 % of the shares that is paid out per report (score)

data = [
    "Skell Technology", "Global tech group with its seat on Auroa: pays well for tech parts and precision weapons. Its reach ends where its drones and bases end.", False, 1.0,
    {"TCH": 1.3, "W%d" % weapon_types.SMG: 1.2, "W%d" % weapon_types.SNR: 1.25, "W%d" % weapon_types.DMR: 1.2}, 0.85, 2000,

    "Sentinel Corp", "The army behind Skell: wants combat supplies and heavy weapons. Strong on Auroa, far weaker overseas.", False, 1.0,
    {"CNTR": 1.3, "W%d" % weapon_types.ASR: 1.2, "W%d" % weapon_types.LMG: 1.25, "W%d" % weapon_types.STG: 1.2, "W%d" % weapon_types.GRL: 1.2}, 0.85, 3000,

    "Haven Relief", "Aid network for civilians, needs medicine and supplies.", True, 0.8,
    {"MED": 1.4, "CL": 1.15}, 0.8, 300,

    "Erewhon Free Market", "Civilian market, tools and handguns for self defence.", True, 0.85,
    {"W%d" % weapon_types.HDG: 1.3, "CL": 1.2, "W%d" % weapon_types.SMG: 1.0, "CNTR": 1.0}, 0.75, 400,

    "Auroa Farmers' Co-op", "Farmers who need spare parts and a way to defend the land.", True, 0.8,
    {"CNTR": 1.1, "CL": 1.2, "W%d" % weapon_types.HDG: 1.15, "W%d" % weapon_types.DMR: 1.0}, 0.8, 250,

    "Northgate Logistics", "Supply company far from home. Nobody says who pays the bills.", False, 0.95,
    {"CNTR": 1.2, "MED": 1.1, "W%d" % weapon_types.ASR: 1.15, "W%d" % weapon_types.STG: 1.1, "TCH": 1.05}, 0.85, 250,

    "Greenfield Trading", "Trading house with unnamed owners. Pays for what the resistance needs.", True, 0.9,
    {"CL": 1.15, "MED": 1.15, "W%d" % weapon_types.HDG: 1.1, "W%d" % weapon_types.DMR: 1.15, "CNTR": 1.1}, 0.8, 250,

    "Meridian Intelligence Group", "Intelligence contractor: pays for tech parts and quiet weapons.", False, 1.0,
    {"TCH": 1.25, "W%d" % weapon_types.SMG: 1.15, "W%d" % weapon_types.SNR: 1.15, "CNTR": 1.0}, 0.85, 350,
]

def share_scores(i: int) -> dict:
    '''Scores a share of the firm costs, with their weight: the (up to 2) non-weapon categories it needs most.'''
    out = {k: f for k, f in data[i*R_LENGTH+C_CAT].items() if not k.startswith("W")}
    top = sorted(out, key=lambda k: -out[k])[:2]
    return {k: out[k] for k in top} or {"CNTR": 1.0}

# Yield policy per firm: it decides in which score types a firm yields. "core": scores it focuses on (weight 1 = category factor),
# "side": further scores it also yields in for other products, with "side_weight" (relative to the core), "steps": firm sizes from which
# it takes up one more score type (small firms focus on few). A giant like Skell stays focused on its branch with small side yields.
YIELD_DEFAULT = {"side": ("CNTR", "CL", "MED", "TCH", "CV"), "side_weight": 0.8, "steps": (350, 600, 1000)}
YIELD_POLICY = {
    0: {"core": ("TCH",), "side": ("CNTR", "CL", "MED"), "side_weight": 0.15, "steps": (0, 0, 0)},   # focused giant, serves other products on the side
    1: {"core": ("CNTR",), "side": ("MED", "TCH", "CL"), "side_weight": 0.2, "steps": (0, 0, 0)},
    2: {"side": ("CNTR", "TCH", "CV"), "side_weight": 0.5, "steps": (500, 900, 1500)},   # aid network: stays on its mission
    3: {"side": ("MED", "TCH", "CV"), "side_weight": 0.9, "steps": (300, 450, 700)},   # market: takes up everything quickly
    4: {"side": ("MED", "TCH", "CV"), "side_weight": 0.7, "steps": (400, 700, 1200)},
}

def yield_scores(i: int, size: float) -> dict:
    '''Scores the firm yields in at its size, following its firm policy.'''
    pol = {**YIELD_DEFAULT, **YIELD_POLICY.get(i, {})}
    own = {k: f for k, f in data[i*R_LENGTH+C_CAT].items() if not k.startswith("W")}
    core = pol.get("core") or tuple(sorted(own, key=lambda k: -own[k]))
    pool = {k: own.get(k, 1.0) for k in core}
    for k in pol["side"]:
        pool.setdefault(k, pol["side_weight"] * max(pool.values(), default=1.0))
    n = 1 + sum(size >= t for t in pol["steps"])
    return dict(list(pool.items())[:max(n, len(core) if i < 2 else 1)])

def share_score(i: int) -> str:
    '''Main score of a firm.'''
    return next(iter(share_scores(i)))

def count() -> int:
    return data.__len__() // R_LENGTH

def name(i: int) -> str:
    return data[i*R_LENGTH+C_NAME]

def text(i: int) -> str:
    return data[i*R_LENGTH+C_TEXT]

def is_good(i: int) -> bool:
    return data[i*R_LENGTH+C_GOOD]

def is_military_cat(c: str) -> bool:
    return c.startswith("W") or c == "TCH"

def is_military_or_tech(i: int) -> bool:
    '''A firm with weapons or technology in its demand is always raided by Skell, never bought.'''
    return any(is_military_cat(c) for c in data[i*R_LENGTH+C_CAT])

def takeover_competition(i: int) -> float:
    '''0..~2: how strongly a good firm works against Skell: share of military (weapon) demand, raised by the overlap with Skell's own categories.'''
    cats = data[i*R_LENGTH+C_CAT]
    total = sum(cats.values())
    weapons_f = sum(f for c, f in cats.items() if is_military_cat(c))
    if total <= 0 or weapons_f <= 0:
        return 0.0
    skell = data[C_CAT]
    overlap = sum(f for c, f in cats.items() if is_military_cat(c) and c in skell)
    return weapons_f / total * (1 + overlap / weapons_f)

def takeover_chance(i: int, firm_size: float) -> float:
    '''Chance per report that Skell takes over the firm i. Evil competitors (e.g. Meridian, Northgate) are attackable too, but less often.'''
    if i < 2:
        return 0.0
    popularity = min(1.0, firm_size / data[C_SIZE] / TAKEOVER_SIZE_RATIO)
    if not data[i*R_LENGTH+C_GOOD]:
        return min(1.0, TAKEOVER_BASE * EVIL_TAKEOVER_FACTOR * takeover_competition(i) * popularity)
    if is_offshore(i):
        return min(1.0, OFFSHORE_BASE_CHANCE * OFFSHORE_FACTOR * popularity)
    return min(1.0, TAKEOVER_BASE * takeover_competition(i) * popularity)

def raid_share(firm_size: float) -> float:
    '''Probability that a takeover is a raid (otherwise a buyout): high for small firms, falls with size.'''
    return RAID_MAX - (RAID_MAX - RAID_MIN) * min(1.0, firm_size / BUYOUT_SIZE)

def category_factor(i: int, category: str) -> float:
    return data[i*R_LENGTH+C_BASE] * data[i*R_LENGTH+C_CAT].get(category, data[i*R_LENGTH+C_DEFAULT_CAT])

def size(i: int) -> int:
    return data[i*R_LENGTH+C_SIZE]

def growth_rate(i: int) -> float:
    return GROWTH_PER_1000 if i < 2 else YOUNG_GROWTH_PER_1000

def job_firm_of(team_id: int) -> int:
    '''Firm index of the firm that employs for this team, -1 if the job has no firm.'''
    for b, ts in JOB_FIRMS.items():
        if team_id in ts:
            return b
    return -1

def interests(i: int, ratio: float = 1.0) -> list:
    '''Categories the firm demands. Skell / Sentinel buy everything; young firms only their first categories, widening with growth (ratio = size / start size).'''
    keys = list(data[i*R_LENGTH+C_CAT].keys())
    if i < 2:
        return keys
    return keys[:CORE_INTERESTS + max(0, int((ratio - 1) / INTEREST_STEP + 1e-9))]

# Newgen firms: good firms that appear after the raid aftermath has cooled down (lore: after the raid people are too scared to found firms for RAID_COOLDOWN reports; then they dare again). They behave like the first good firms. Generated per run, saved in localdata.
BASE_COUNT = data.__len__() // R_LENGTH
NEWGEN_FIRST = BASE_COUNT   # ids of the generated firms start here
# good firms overseas, out of Skell's reach: they appear after the presquad raid. No hard cap, only the worth of the products regulates it.
OFFSHORE_SPAWN_CHANCE = 0.5   # per report after the cooldown, at most (scaled down by NEWGEN_PROFIT_MIN like NewGen firms)
OFFSHORE_FACTOR = 0.2   # Skell's takeover chance on them compared to a comparable firm on Auroa
OFFSHORE_BASE_CHANCE = 0.10   # stands in for the competition value (they have no weapon demand)
OFFER_SURCHARGE = 0.25   # Skell pays this much on top of the share value when it buys the player's shares
DECLINED_RAID_CHANCE = 0.25   # per report: Skell raids a firm whose owner refused the offer
CRISIS_CHANCE = 0.05   # per report: a good firm runs into a crisis on its own (bad harvest, lost shipment, unrest ...), independent of the player
CRISIS_CHANCE_UNSUPPLIED = 0.08   # same, if the player delivered nothing the firm needs for SUPPLY_REPORTS reports (it buys elsewhere, dearer)
SUPPLY_REPORTS = 4
SUPPLY_CUT_FACTOR = 2.5   # takeover chance factor of a firm that is the substitute supplier of another good firm (Skell cuts the supply chain)
SUPPLY_CUT_CHANCE = 0.10   # minimum takeover chance of such a firm (also if it does not compete with Skell's weapons)
GIANT_ACT_CHANCE = 0.35   # per report: the giants act against a substitute supplier (they weigh buyout / embargo / exclusive contract, at most one move per report)
GIANT_ACT_THRESHOLD = 0.3   # minimum score of the best option, below that they wait
EMBARGO_LENGTH = (3, 5)   # reports a Sentinel embargo lasts
EMBARGO_GROWTH_FACTOR = 0.5   # growth from deliveries to an embargoed firm
EXCLUSIVE_PRICE_FACTOR = 0.87   # price of a firm under an exclusive contract (Skell dictates it)
EXCLUSIVE_SKELL_SHARE = 0.2   # share of the growth of such a firm that goes to Skell
EMBARGO_CRISIS_FACTOR = 2.5   # crisis chance factor of an embargoed firm (blocked transport)
GIANT_PRICE_PRESSURE = 0.15   # price loss of a good firm that grew to GIANT_PRESSURE_RATIO times its base size (Skell and Sentinel undercut it)
GIANT_PRESSURE_RATIO = 3.0
SUBSTITUTE_DELAY = 3   # reports an unsupplied firm needs to find a substitute supplier (a healthy good firm with the same product interest)
CRISIS_LENGTH = (2, 6)   # a crisis lasts this many reports
CRISIS_SHRINK = 0.15   # the firm shrinks by this much of its size per report of crisis (autonomous growth and the player's help can offset it)
BANKRUPT_RATIO = 0.5   # bankrupt below this share of the base size
CRISIS_WARN_RATIO = 0.7   # below this share of the base size the firm is marked as in crisis
REPLACE_DELAY = (3, 6)   # reports until a new good firm is founded after a bankruptcy (min, max)
NEWGEN_SPAWN_CHANCE = 0.3   # per report after the cooldown, at most (scaled down by NEWGEN_PROFIT_MIN)
NEWGEN_PROFIT_MIN = 0.65   # worth of the chosen products (best price factor / (1 + firms serving it)) at which a founding is worth it fully; below, the chance shrinks proportionally
_BASE_DATA = list(data)
NEWGEN_NAMES = (["Black", "Iron", "Silent", "Grey", "Northern", "Vantage", "Cobalt", "Ridge", "Halcyon", "Obsidian", "Kestrel", "Meridian Gate"],
                ["Holdings", "Dynamics", "Freight", "Consulting", "Industries", "Partners", "Ventures", "Solutions"])
NEWGEN_TEXT = "Young contractor with military interests. Started after the raids, once people dared again."
NEWGEN_TEXT_MIXED = "Young contractor with a wide shopping list. Started after the raids, once people dared again."
NEWGEN_EXTRA_KEYS = ["CNTR", "MED", "CL", "CV"]   # besides weapons and TCH, generated firms may also demand the supply products
OFFSHORE_NAMES = ["Pacific Aid Network", "Coral Sea Trading", "Harbourlight Relief", "Southern Cross Co-op", "Meridian Isles Market", "Tidewater Supply",
                 "Reef Harvest Union", "Lagoon Medical Supply", "Windward Traders", "Palm Bay Co-op", "Seabird Relief Fund", "Atoll Goods Exchange"]
OFFSHORE_TEXT = "Good firm overseas. Skell's drones and bases do not reach this far, so it is hard to take over."
OFFSHORE_CATS = [{"MED": 1.3, "CL": 1.15}, {"CNTR": 1.2, "CL": 1.1}, {"CL": 1.2, "CV": 1.1},
                 {"MED": 1.25, "CV": 1.15}, {"MED": 1.2, "CNTR": 1.15}, {"CNTR": 1.25, "CV": 1.1},
                 {"MED": 1.2, "CL": 1.1, "CV": 1.05}, {"CNTR": 1.15, "CL": 1.1, "MED": 1.05}]
OFFSHORE_JITTER = 0.06   # each multiplier of a template is shifted by up to this much, so no two firms are identical

_OFFSHORE = set()   # ids of the generated firms that are offshore (the others are plain newgen firms)

def rebuild(records: list) -> None:
    '''Appends the generated firms (records: [name, text, categories, size]) to the static firm data.'''
    data[:] = _BASE_DATA
    _OFFSHORE.clear()
    for rec in records:
        name_, text_, cats, size_ = rec[:4]
        if len(rec) > 4 and rec[4]:   # 5th element: offshore firm
            _OFFSHORE.add(NEWGEN_FIRST + len(data) // R_LENGTH - BASE_COUNT)
        data.extend([name_, text_, True, 1.0, dict(cats), 0.85, size_])   # generated firms are not evil

def is_offshore(i: int) -> bool:
    return i in _OFFSHORE

