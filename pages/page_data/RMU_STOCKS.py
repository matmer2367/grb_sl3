from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import buyers
from utils import text_list

CHART_HEIGHT = 8
CHART_ROUNDS = 12

SHARE_STEP = 5   # percent per key press

selected = 0   # firm shown in the chart
last_action = ""   # feedback line for the last buy / sell

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MARKET"
        if result.result == "h":
            self.next_prompt_id = "RMU_STOCKS_HELP"
        b = selected if functions.firm_exists(selected) else 0
        global last_action
        name = buyers.name(b).upper()
        if result.result == "b":
            before = functions.get_shares(b)
            cost = functions.get_share_price_total(b, SHARE_STEP)
            if functions.buy_shares(b, SHARE_STEP):
                bought = functions.get_shares(b) - before
                last_action = f"BOUGHT {bought}% OF {name} FOR {functions.price_to_str(cost)}"
            else:
                if functions.get_other_shares(b) > 0 and functions.get_shares(b) >= functions.get_max_shares(b):
                    last_action = f"BUY FAILED: YOUR OTHER CHARACTER OWNS {functions.get_other_shares(b)}% OF {name}, NO MORE SHARES FREE"
                else:
                    last_action = f"BUY FAILED: NOT ENOUGH POINTS OR MAX HOLDING REACHED ({name})"
            self.next_prompt_id = "RMU_STOCKS"
        if result.result == "v":
            have = min(SHARE_STEP, functions.get_shares(b))
            if have > 0:
                pay = {k: v * have for k, v in functions.get_share_sell_price(b).items()}
                functions.sell_shares(b, SHARE_STEP)
                last_action = f"SOLD {have}% OF {name}: {functions.price_to_str(pay)} CREDITED WITH THE NEXT REPORT"
            else:
                last_action = f"SELL FAILED: YOU OWN NO SHARES OF {name}"
            self.next_prompt_id = "RMU_STOCKS"

    def handleOptionInput(self, result: UserInputResult):
        global selected
        n = result.result - 1
        if n in functions.get_active_buyers():
            selected = n
        self.next_prompt_id = "RMU_STOCKS"

    def handleStringInput(self, result: UserInputResult):
        self.next_prompt_id = "RMU_STOCKS"

    def on_next_prompt_id_changed(self):
        pass

def change_str(b: int) -> str:
    cur = localdata.round_number
    if cur < 1:
        return "   n/a"
    prev = functions.get_stock_price(b, cur - 1)
    return f"{(functions.get_stock_price(b) / prev - 1) * 100:+5.1f}%"

def status_str(b: int) -> str:
    tags = []
    if buyers.is_offshore(b):
        tags.append("OVERSEAS")
    if functions.is_firm_in_crisis(b):
        tags.append("CRISIS")
    if str(b) in localdata.firm_exclusive:
        tags.append("EXCL?")
    if localdata.round_number < localdata.firm_embargo.get(str(b), 0):
        tags.append("EMBARGO")
    return ",".join(tags)

def get_table_str() -> str:
    heads = ["[NO.]", "FIRM", "", "SIZE", "PRICE", "CHANGE", "STATUS"]   # column 2: GOOD / EVIL (4 characters, colored)
    rows = []
    any_status = any(status_str(b) for b in functions.get_active_buyers())
    if not any_status:
        heads[6] = ""   # no column header as long as no firm has a status
    for b in functions.get_active_buyers():
        mark = ">" if b == selected else " "
        good = functions.is_good_firm(b)
        kind = f"{bcolors.GREEN}GOOD{bcolors.ENDC}" if good else f"{bcolors.RED}EVIL{bcolors.ENDC}"
        rows.append([f"{mark}[{b+1}]", buyers.name(b), kind, f"{functions.get_firm_size(b):.0f}", f"{functions.get_stock_price(b):.1f}", change_str(b), status_str(b)])
    w = [max(len(heads[c]), *(len(r[c]) for r in rows)) for c in range(7)]
    w[2] = 4
    def fmt(cells):
        return " ".join([cells[0].ljust(w[0]), cells[1].ljust(w[1]), cells[2], cells[3].rjust(w[3]), cells[4].rjust(w[4]), cells[5].rjust(w[5]), cells[6].ljust(w[6])]).rstrip()
    heads[2] = "    "
    return fmt(heads) + "\n" + "".join(fmt(r) + "\n" for r in rows)

def get_chart_str() -> str:
    b = selected if functions.firm_exists(selected) else 0
    hist = functions.get_stock_history(b, CHART_ROUNDS)
    lo, hi = min(hist), max(hist)
    pad = max((hi - lo) * 0.1, hi * 0.02)
    lo, hi = lo - pad, hi + pad
    rows = []
    last_row = round((hi - hist[-1]) / (hi - lo) * (CHART_HEIGHT - 1))
    for r in range(CHART_HEIGHT):
        level = hi - (hi - lo) * r / (CHART_HEIGHT - 1)
        line = ""
        for v in hist:
            nearest = round((hi - v) / (hi - lo) * (CHART_HEIGHT - 1))
            line += " * " if nearest == r else "   "
        now = f"<- NOW {hist[-1]:.1f}" if last_row == r else ""
        rows.append(f"{level:7.1f} |{line}{now}")
    first = localdata.round_number - hist.__len__() + 1
    axis = "        +" + "---" * hist.__len__()
    labels = "         " + "".join(f"{(first + i) % 100:>2} " for i in range(hist.__len__()))
    return f"STOCK CHART {buyers.name(b).upper()} (LAST {hist.__len__()} REPORTS)\n" + "\n".join(rows) + f"\n{axis}\n{labels}\n"

def get_shares_str() -> str:
    b = selected if functions.firm_exists(selected) else 0
    own = functions.get_shares(b)
    have = ", ".join(f"{k}:{functions.get_score_value(k)}" for k in buyers.share_scores(b))
    out = f"{buyers.name(b).upper()}: OWN {own}%  HAVE {have}\n"
    out += f"PER 1%: BUY {functions.price_to_str(functions.get_share_price(b))}  SELL {functions.price_to_str(functions.get_share_sell_price(b))}\n"
    out += f"PAYOUT/REPORT: {functions.price_to_str(functions.get_payout(b)) or 'NONE'}\n"
    if b < 2:
        out += f"MAX {buyers.GIANT_MAX_SHARE}%, PAID IN BR\n"
    if functions.get_own_firm() == b:
        out += f"EMPLOYED HERE (>{buyers.MANAGER_SHARE}% = MANAGER)\n"
    return out

def get_mine_str() -> str:
    mine = functions.get_player_firms()
    parts = [f"{buyers.name(f).upper()} {functions.get_shares(f)}%" for f in mine]
    parts += [f"{f['name'].upper()} {f.get('share', 80)}% (OWN, {f['kind']})" for f in localdata.own_firms]
    if not parts:
        return ""
    return "MINE: " + ", ".join(parts) + "\n" + "-" * text_list.WIDTH + "\n"

def get_stocks_str() -> str:
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    return (
        f"{bar}\n STOCKS   (AFTER REPORT {localdata.round_number})\n{bar}\n"
        + f"{functions.get_score_overview_all_string()}\n" + thin + "\n"
        + get_table_str() + thin + "\n"
        + get_chart_str() + thin + "\n"
        + get_shares_str() + thin + "\n"
        + get_mine_str()
        + (f"{last_action}\n" if last_action else "") +
        f"[B] BUY {SHARE_STEP}%  [V] SELL {SHARE_STEP}%\n"
        "[NUMBER] SHOW FIRM  [H] HELP  [Q] BACK\n"
    )

#mandatory
msg = [
    lambda: get_stocks_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.PromptKeyOption(30, "B", "BUY SHARES"),
            console_prompt.PromptKeyOption(31, "V", "SELL SHARES"),
            console_prompt.PromptKeyOption(32, "H", "HELP"),
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(1, 99), userInput.CharCondition("b"), userInput.CharCondition("v"), userInput.CharCondition("h")]}
