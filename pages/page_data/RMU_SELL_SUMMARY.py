from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
import functions
from gamedata import scoretypes, squads, buyers
import localdata

# Filled by the sell page / the headshots page right before this screen is shown
sold_items = []     # [(item name, amount)]
earned = []         # [(score code, earned value, new total)]
sold_lines = []     # [(buyer name, moral code, moral value)] per sale
sources = []        # [(label, score code, value)] where the surpluses of this report came from
sold_weapons = []   # [(weapon name, buyer name index, [(code, value)], moral code, moral value)]
kills_gained = 0
headshots_gained = 0
hair_turned_white = False   # the person survived long enough: the hair color changed this report
next_id = "RMU_MENUE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            global hair_turned_white
            hair_turned_white = False
            sold_lines.clear()
            sold_weapons.clear()
            self.next_prompt_id = functions.next_page_after_round(next_id)
        if result.result == "v":
            # cover the tracks of this report: the raid cannot happen after it
            functions.buy_raid_cover(squads.COVER_TRACKS_PRICE, squads.COVER_TRACKS_REPORTS)
            self.next_prompt_id = "RMU_SELL_SUMMARY"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def score_name(code: str) -> str:
    d = scoretypes.data
    for i in range(d.__len__() // scoretypes.R_LENGTH):
        if d[i*scoretypes.R_LENGTH+scoretypes.C_CODE] == code:
            return d[i*scoretypes.R_LENGTH+scoretypes.C_NAME]
    return code

def firms_str(thin: str) -> str:
    '''Everything about the own firms after this report (they were processed right before the summary).'''
    from gamedata import own_firms as tf
    stock = functions.own_stock_firms()
    if not localdata.own_firms and not stock:
        return ""
    text = f"{thin}\nMY FIRMS:\n"
    for f in localdata.own_firms:
        text += f"  {f['name']}" + (" (OFFSHORE)" if f["offshore"] else "") + f"  [{f['kind']}]\n"
        text += f"      STATUS".ljust(26, ".") + f"{f['last']}\n"
        text += f"      SIZE".ljust(26, ".") + f"{f['size']:.0f}\n"
        text += f"      CAPITAL".ljust(26, ".") + f"{f['capital']:.0f} BR\n"
        text += f"      INPUT STORAGE ({functions.own_input_type(f)})".ljust(26, ".") + f"{f['pool']:.0f}\n"
        text += f"      EATS PER REPORT".ljust(26, ".") + f"{functions.own_need(f):.0f} {functions.own_input_type(f)}\n"
        text += f"      PRODUCED THIS REPORT".ljust(30, ".") + f"+{f['out']} {f['kind']}\n"
    if stock:
        text += f"  OWNED THROUGH STOCKS ({tf.OWN_SHARE}%+):\n"
        for b in stock:
            pay = functions.price_to_str(functions.get_payout(b)) or "-"
            text += f"      {buyers.name(b)}".ljust(26, ".") + f"SHARE {functions.get_shares(b)}%  SIZE {functions.get_firm_size(b):.0f}  PAYS {pay}\n"
    return text

def get_summary_str() -> str:
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    text = f"{bar}\n SELL SUMMARY\n{bar}\n"

    text += "SOLD ITEMS:\n"
    if sold_items.__len__() == 0:
        text += "  (nothing sold)\n"
    for name, amount in sold_items:
        text += f"  {name}".ljust(40, ".") + f"x{amount}\n"

    if sold_weapons.__len__() > 0:
        text += "SOLD WEAPONS:\n"
        for name, b, vals, mcode, mval in sold_weapons:
            text += f"  {name} -> {buyers.name(b)}".ljust(52, ".") + ",".join(f"{c}:{v}" for c, v in vals) + "\n"
    all_sales = list(sold_lines) + [(buyers.name(b), mcode, mval) for (_, b, _, mcode, mval) in sold_weapons]
    if all_sales.__len__() > 0:
        text += "BUYERS (MORAL BONUS):\n"
        seen = {}
        for bname, mcode, mval in all_sales:
            seen[(bname, mcode)] = seen.get((bname, mcode), 0) + mval
        for (bname, mcode), mval in seen.items():
            text += f"  {bname}".ljust(40, ".") + f"+{mval} {mcode}\n"
    text += f"{thin}\nKILLS: {kills_gained:+d}   HEADSHOTS: {headshots_gained:+d}\n{thin}\n"

    if hair_turned_white:
        text += "YOUR HAIR TURNED WHITE.\n  So many reports survived, the underground has marked you.\n  Change the hair color to WHITE in the character creator.\n" + thin + "\n"

    text += "SCORE EARNED:\n"
    shown = list(earned)   # list every score, also the ones that did not change
    if shown.__len__() == 0:
        text += "  (no score earned)\n"
    computed = {scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_CODE] for i in range(scoretypes.data.__len__() // scoretypes.R_LENGTH) if scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_IS_COMPUTED]}
    grand = 0
    for code, value, total in shown:
        sign = "+" if value > 0 else ""
        text += f"  {score_name(code)} [{code}]".ljust(32, ".") + f"{sign}{value}".rjust(8) + f"   (TOTAL: {total})\n"
        by_label = {}
        for label, c, v in sources:
            if c == code:
                by_label[label] = by_label.get(label, 0) + v
        rest = value - sum(by_label.values())
        if code in computed:
            by_label["RECALCULATED FROM OTHER SCORES"] = rest
        elif rest != 0:
            by_label["OTHER (SHARE PURCHASES, EARLIER SESSION)"] = rest
        for label, v in by_label.items():
            if v != 0:
                text += f"      {label}".ljust(46, ".") + f"{v:+d}".rjust(8) + "\n"
        if code not in computed:
            grand += value
    if shown.__len__() > 0:
        text += thin + "\n" + "  SUM OF ALL SCORES (WITHOUT COMPUTED)".ljust(32, ".") + f"{grand:+d}".rjust(16) + "\n"
    text += firms_str(thin)
    if functions.raid_can_be_delayed():
        text += f"\n[v] COVER TRACKS ({squads.COVER_TRACKS_PRICE}): no chance of being found after this report"
        if localdata.cover_reports > 0:
            text += f"\n    (you are covered for {localdata.cover_reports} more report(s))"
        text += "\n" + bar
    return text + bar if not functions.raid_can_be_delayed() else text

#mandatory
msg = [
    lambda: get_summary_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("SELL SUMMARY"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("v")]}
