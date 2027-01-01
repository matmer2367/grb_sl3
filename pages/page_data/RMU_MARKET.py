from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, item_types, unlocking_types, buyers, teams, weapon_states, weapon_types
from utils import item_statistics, text_list, weapon_list
from pages.page_data import RMU_SELL_SUMMARY

WEAPON_NUMBER_OFFSET = 100   # numbers >= 100 pick a weapon of the weapon storage (storage row = number - 100)
CHART_CATEGORIES = ["TCH", "CNTR", "MED", "CL"] + ["W%d" % t for t in range(8)]
CHART_HEIGHT = 7
CHART_ROUNDS = 12

current_search_text = ""
buyer_choice = -1       # -1 = best price, otherwise the buyer index; applies only to items put into the cart afterwards
chart_index = 0
weapon_cart = {}        # storage row -> buyer index chosen when the weapon was put into the cart (sold with C, reset with R)
pending_stats = None    # (cart, round) of the sale whose statistics line is written when the report is final
sold_weapons = []       # weapons sold in this visit: (name, buyer, [(code, value)], moral code, moral value)

class DefInputHandler(InputHandler):
    takes_empty_input = True   # empty Enter clears the search
    def handleCharInput(self, result: UserInputResult):
        global buyer_choice, chart_index
        if result.result == "q":
            localdata.switch_pending = False   # leaving the market cancels a pending character switch
            weapon_cart.clear()
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "r":
            reset_sell_card()
            self.next_prompt_id = "RMU_MARKET"
        if result.result == "b":
            opts = functions.get_sellable_buyers()
            if opts.__len__() < 2:
                buyer_choice = -1
            else:
                nxt = [b for b in opts if b > buyer_choice]
                buyer_choice = nxt[0] if nxt else -1
            self.next_prompt_id = "RMU_MARKET"
        if result.result == "t":
            chart_index = (chart_index + 1) % CHART_CATEGORIES.__len__()
            self.next_prompt_id = "RMU_MARKET"
        if result.result == "s":
            self.next_prompt_id = "RMU_STOCKS"
        if result.result == "h":
            self.next_prompt_id = "RMU_MARKET_HELP"
        if result.result == "c":
            # the kill entry screens can jump back (Return): remember everything before the sale is booked
            functions.take_sell_snapshot({"weapon_cart": dict(weapon_cart), "sold_weapons": list(sold_weapons)})
            # the sold items belong to the round that is being reported next (round_number + 1); logged once the report is final
            global pending_stats
            pending_stats = (list(localdata.market_cart), localdata.round_number + 1)
            sold_items = get_sold_items_for_summary()
            lines = functions.add_sell_values_to_score_surpluses()
            sell_weapon_cart()
            RMU_SELL_SUMMARY.sold_items = sold_items
            RMU_SELL_SUMMARY.sold_lines = [(buyers.name(b), mcode, mval) for (_, _, b, mcode, mval) in lines]
            RMU_SELL_SUMMARY.sold_weapons = list(sold_weapons)
            sold_weapons.clear()
            reset_sell_card()
            self.next_prompt_id = "REGISTER_KILLS_CURRENT"

    def handleOptionInput(self, result: UserInputResult):
        number = result.result
        if number >= WEAPON_NUMBER_OFFSET:
            sell_weapon(number - WEAPON_NUMBER_OFFSET)
        else:
            add_to_sell_item(number)
        self.next_prompt_id = "RMU_MARKET"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_MARKET"

    def on_next_prompt_id_changed(self):
        pass

def sell_weapon(storage_row: int):
    """Puts a stored weapon into the cart or takes it out again."""
    if not (0 <= storage_row < localdata.weapons_storage.__len__() // localdata.WEAPONS_STORAGE_R_LENGTH):
        return
    if storage_row in weapon_cart:
        del weapon_cart[storage_row]
    else:
        weapon_cart[storage_row] = buyer_choice

def sell_weapon_cart():
    """Sells all weapons of the cart (highest row first, so the rows stay valid)."""
    sold_weapons.clear()
    for row in sorted(weapon_cart, reverse=True):
        wid, b, vals, mcode, mval = functions.sell_weapon_from_storage(row, weapon_cart[row])
        sold_weapons.insert(0, (weapon_list.get_name(wid), b, vals, mcode, mval))
    weapon_cart.clear()

def get_item_cart_amount(item_id: int) -> int:
    d = localdata.market_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    amount = 0
    for i in range(d.__len__() // drlen):
        if d[i*drlen+localdata.SELLING_CART_ITEM_ID] == item_id:
            amount += d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT]
    return amount

def item_matches_search(item_id: int) -> bool:
    if current_search_text == "":
        return True
    needle = current_search_text.lower()
    name = items.data[item_id*items.R_LENGTH+items.C_NAME]
    type_name = item_types.data[items.data[item_id*items.R_LENGTH+items.C_TYPE]]
    return needle in name.lower() or needle in type_name.lower()

def get_permitted_buy_ids() -> set:
    # rows of the unlockings table are localdata.UNLOCKINGS_R_LENGTH wide (type, slot, value, order)
    permitted = functions.get_unlockings_filter(unlocking_types.ITEM_BUY_PERMISSION)
    return {
        permitted[i+localdata.UNLOCKINGS_C_SLOT_ID]
        for i in functions.data_iterate_index(permitted, localdata.UNLOCKINGS_R_LENGTH)
        if permitted[i+localdata.UNLOCKINGS_C_VALUE_ID]
    }

def item_is_permitted_to_buy(item_id: int) -> bool:
    return item_id in get_permitted_buy_ids()

def pct(factor: float) -> str:
    return f"{(factor - 1) * 100:+.0f}%"

def offer_str(b: int, factor: float) -> str:
    return f"{buyers.name(b)} {pct(factor)}"

def get_buyers_str() -> str:
    out = ""
    opts = functions.get_sellable_buyers()
    own = functions.get_own_firm()
    if functions.is_spy_job():
        out += (f"SPY JOB: SKELL BOUGHT {buyers.name(own).upper()}. YOU DELIVER NOTHING TO IT.\n"
                f"YOU GATHER INTEL ({functions.SPY_INTEL_TYPE.get(own, 'MLK')} +{functions.SPY_INTEL_PER_REPORT} PER REPORT) AND SELL TO OTHERS.\n")
    elif own >= 0 and not functions.is_manager():
        out += f"YOUR EMPLOYER {buyers.name(own).upper()} TAKES WHAT IT NEEDS. YOU ARE NO MANAGER THERE.\n"
    for b in opts:
        mark = ">" if buyer_choice == b else " "
        kind = f"{bcolors.GREEN}GOOD{bcolors.ENDC}" if functions.is_good_firm(b) else f"{bcolors.RED}EVIL{bcolors.ENDC}"
        out += f"{mark} {buyers.name(b):<22} {kind}\n"
    sel = "BEST PRICE (THE BUYER WITH THE HIGHEST OFFER)" if buyer_choice not in opts else buyers.name(buyer_choice).upper()
    m = int(buyers.MORAL_SURCHARGE*100)
    out += f"\nYOUR CHOICE: {sel}\n  Applies to the items you add next. Change it with [b].\n"
    if buyer_choice not in opts:
        out += "  The best buyer can change with the amount: a big sale saturates one buyer, so another one pays more.\n"
    out += f"  BONUS ON TOP OF THE PRICE: SALE TO A GOOD BUYER = {m}% OF THE VALUE AS LB, TO AN EVIL BUYER = {m}% AS BR\n"
    return out

def get_demand_str() -> str:
    out = "DEMAND NOW (BEST BUYER):\n"
    cats = []
    for cat in CHART_CATEGORIES:
        hist = functions.get_best_factor_history(cat, 2)
        b, f = functions.get_best_buyer(cat)
        trend = "  " if hist.__len__() < 2 or hist[-2] is None else ("^" if hist[-1] > hist[-2] else "v" if hist[-1] < hist[-2] else "=")
        cats.append(f"{cat_label(cat):<4}{pct(f):>5}{trend} {buyers.name(b)[:12]:<12}")
    for i in range(0, cats.__len__(), 2):
        out += "  " + " | ".join(cats[i:i+2]) + "\n"
    return out

def cat_label(cat: str) -> str:
    if cat.startswith("W"):
        return weapon_types.data[int(cat[1:])].upper()[:4] if hasattr(weapon_types, "data") else cat
    return cat

def get_chart_str() -> str:
    cat = CHART_CATEGORIES[chart_index]
    hist = functions.get_best_factor_history(cat, CHART_ROUNDS, buyer_choice)
    vals = [v for v in hist if v is not None]
    lo, hi = min(vals + [0.8]), max(vals + [1.2])
    rows = []
    for r in range(CHART_HEIGHT):
        level = hi - (hi - lo) * r / (CHART_HEIGHT - 1)
        line = ""
        for v in hist:
            if v is None:   # the firm did not exist yet
                line += "   "
                continue
            nearest = round((hi - v) / (hi - lo) * (CHART_HEIGHT - 1))
            line += " * " if nearest == r else " . " if r == CHART_HEIGHT // 2 else "   "
        last_row = round((hi - hist[-1]) / (hi - lo) * (CHART_HEIGHT - 1))
        now = f"<- NOW {(hist[-1] - 1) * 100:+.0f}%" if last_row == r else ""
        rows.append(f"{(level - 1) * 100:+4.0f}% |{line}{now}")
    first = localdata.round_number - hist.__len__() + 2   # the last point is the price of the report that comes next (header: REPORT n+1)
    axis = "      +" + "---" * hist.__len__()
    labels = "       " + "".join(f"{(first + i) % 100:>2} " for i in range(hist.__len__()))
    who = "BEST OFFER" if buyer_choice not in functions.get_sellable_buyers(cat) else buyers.name(buyer_choice).upper()   # a buyer who does not buy the category falls back to the best offer
    return f"PRICE CHART {cat_label(cat)} ({who}, LAST {hist.__len__()} REPORTS)   [t] NEXT CATEGORY\n" + "\n".join(rows) + f"\n{axis}\n{labels}\n"

def get_items_str() -> str:
    permitted_ids = get_permitted_buy_ids()
    rows = []
    for i in range(items.data.__len__() // items.R_LENGTH):
        if not item_matches_search(i):
            continue
        name = items.data[i*items.R_LENGTH+items.C_NAME]
        cart_amount = get_item_cart_amount(i)
        b, vals, _, _ = functions.get_item_sell_offer(i, 1, buyer_choice)
        _, dem = functions.get_item_code_demand(i, buyer_choice)
        # one demand per score code (MED and CL of the same item can differ)
        demand = pct(dem[0][1]) if len(dem) == 1 else " ".join(f"{c} {pct(f)}" for c, f in dem)
        price = ",".join(f"{c}:{v}" for c, v in vals)
        # i is the item id, the selection in add_to_sell_item relies on it
        rows.append((i, [f"[{i:>2}]", name, price, buyers.name(b), demand, f"x{cart_amount}" if cart_amount > 0 else ""]))
    if not rows:
        return "NO ITEM MATCHES THE SEARCH\n"
    heads = ["[ID]", "NAME", "PRICE (PER PIECE)", "BUYER", "DEMAND", ""]
    w = [max(len(heads[c]), *(len(r[1][c]) for r in rows)) for c in range(6)]
    def fmt(cells, last=False):
        cells = [cells[0].ljust(w[0]), cells[1].ljust(w[1]), cells[2].ljust(w[2]), cells[3].ljust(w[3]), cells[4].rjust(w[4]), cells[5]]
        return " ".join(cells).rstrip()
    out = bcolors.GREEN + "GREEN" + bcolors.ENDC + " = PERMITTED (CANNOT BE SOLD)\n" + fmt(heads) + "\n"
    for i, cells in rows:
        line = fmt(cells)
        out += (f"{bcolors.GREEN}{line}{bcolors.ENDC}" if i in permitted_ids else line) + "\n"
    return out

def get_weapons_str() -> str:
    r = localdata.WEAPONS_STORAGE_R_LENGTH
    state_names = {weapon_states.DIRTY: "dirty", weapon_states.CLEAN: "clean", weapon_states.BROKEN: "broken"}
    rows = []
    for row in range(localdata.weapons_storage.__len__() // r):
        wid = localdata.weapons_storage[row*r+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
        if not weapon_list.matches_search(wid, current_search_text):
            continue
        state = state_names.get(localdata.weapons_storage[row*r+localdata.WEAPONS_STORAGE_C_WEAPON_STATE], "?")
        b, vals, _, _, _ = functions.get_weapon_sell_offer(row, buyer_choice)
        price = ",".join(f"{c}:{v}" for c, v in vals)
        rows.append([f"[{WEAPON_NUMBER_OFFSET+row:>3}]", weapon_list.get_name(wid), state, price, buyers.name(b), "IN CART" if row in weapon_cart else ""])
    if not rows:
        return "NO WEAPON IN THE STORAGE" + (" MATCHES THE SEARCH" if current_search_text != "" else "") + "\n"
    heads = ["[NO.]", "NAME", "STATE", "PRICE", "BUYER", ""]
    w = [max(len(heads[c]), *(len(r[c]) for r in rows)) for c in range(6)]
    def fmt(cells):
        return " ".join(cells[c].ljust(w[c]) for c in range(6)).rstrip()
    return fmt(heads) + "\n" + "".join(fmt(r) + "\n" for r in rows)

def get_cart_str() -> str:
    d = localdata.market_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    out = ""
    for i in range(d.__len__() // drlen):
        iid = d[i*drlen+localdata.SELLING_CART_ITEM_ID]
        amount = d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT]
        b, vals, mcode, mval = functions.get_item_sell_offer(iid, amount, d[i*drlen+localdata.SELLING_CART_BUYER])
        price = ",".join(f"{c}:{v}" for c, v in vals)
        out += f"{amount}x {items.data[iid*items.R_LENGTH+items.C_NAME]}: {price} (+{mval} {mcode}) -> {buyers.name(b)}\n"
    for row in sorted(weapon_cart):
        wid = localdata.weapons_storage[row*localdata.WEAPONS_STORAGE_R_LENGTH+localdata.WEAPONS_STORAGE_C_WEAPON_ID]
        b, vals, mcode, mval, _ = functions.get_weapon_sell_offer(row, weapon_cart[row])
        out += f"{weapon_list.get_name(wid)}: {','.join(f'{c}:{v}' for c, v in vals)} (+{mval} {mcode}) -> {buyers.name(b)}\n"
    return out if out != "" else "(EMPTY)\n"

def add_to_sell_item(item_id: int):
    if item_id >= items.data.__len__() // items.R_LENGTH or item_is_permitted_to_buy(item_id):
        return
    d = localdata.market_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    for i in range(d.__len__() // drlen):
        if item_id == d[i*drlen+localdata.SELLING_CART_ITEM_ID] and buyer_choice == d[i*drlen+localdata.SELLING_CART_BUYER]:
            d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT] += 1
            return
    d.extend([item_id, 1, buyer_choice])

def get_sold_items_for_summary() -> list:
    d = localdata.market_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    return [
        (items.data[d[i*drlen+localdata.SELLING_CART_ITEM_ID]*items.R_LENGTH+items.C_NAME], d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT])
        for i in range(d.__len__() // drlen)
    ]

def reset_sell_card():
    localdata.market_cart.clear()
    weapon_cart.clear()

def get_market_str() -> str:
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    return (
        f"{bar}\n STOCK MARKET   (REPORT {localdata.round_number + 1})\n{bar}\n"
        "BUYERS:\n" + get_buyers_str() + thin + "\n" +
        get_demand_str() + thin + "\n" +
        get_chart_str() + thin + "\n"
        "RESSOURCES:\n" +
        get_items_str() + thin + "\n"
        "WEAPON STORAGE:\n" +
        get_weapons_str() + thin + "\n"
        "CART:\n" + get_cart_str() + thin + "\n"
        f"{bcolors.YELLOW}(NOTICE: SELL ALL THE ITEMS INGAME BEFORE PRESSING CONTINUE; WEAPONS ARE SOLD WITH CONTINUE){bcolors.ENDC}\n"
        "TYPE IN NUMBER: ITEM ID ADDS TO THE CART, NUMBER FROM 100 ADDS/REMOVES THAT STORED WEAPON\n"
        "TYPE B TO CHANGE THE BUYER (FOR ITEMS ADDED AFTERWARDS), T FOR ANOTHER CHART, S FOR THE STOCKS, H FOR THE BUYER LEGEND, R TO RESET THE CART\n"
        "TYPE TEXT TO SEARCH (NAME OR TYPE):\n"
        f"{weapon_list.search_field_str(current_search_text)}\n"
        "(EMPTY TEXT CLEARS THE SEARCH)\n"
    )

#mandatory
msg = [
    lambda: get_market_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.RESET,
            console_prompt.PromptKeyOption(20, "B", "CHANGE BUYER"),
            console_prompt.PromptKeyOption(21, "T", "CHART"),
            console_prompt.PromptKeyOption(22, "S", "STOCKS"),
            console_prompt.PromptKeyOption(23, "H", "LEGEND"),
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.StringCondition(), userInput.CharCondition("b"), userInput.CharCondition("t"), userInput.CharCondition("s"), userInput.CharCondition("h")]}


def log_pending_stats() -> None:
    global pending_stats
    if pending_stats:
        item_statistics.log_sold_items(pending_stats[0], localdata.SELLING_CART_R_LENGHT, pending_stats[1])
    pending_stats = None

def undo_sale() -> None:
    """Return from the kill entry screens: the sale is taken back, the cart is as it was."""
    global pending_stats
    extra = functions.restore_sell_snapshot()
    weapon_cart.clear()
    weapon_cart.update(extra.get("weapon_cart", {}))
    sold_weapons[:] = extra.get("sold_weapons", [])
    pending_stats = None
