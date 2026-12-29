import textwrap
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
from gamedata import buyers, weapon_types
from ..bcolors import bcolors
import functions

# Legend of the stock market: who the buyers are and how the prices work (no spoilers)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MARKET"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def build_items() -> list:
    items = []
    for b in functions.get_sellable_buyers():
        kind = f"{bcolors.GREEN}GOOD{bcolors.ENDC}" if functions.is_good_firm(b) else f"{bcolors.RED}EVIL{bcolors.ENDC}"
        items.append(f"{buyers.name(b)} ({kind})\n{buyers.text(b)}")
    pct = int(buyers.MORAL_SURCHARGE * 100)
    items.append(
        "PRICES\n"
        "- DEMAND: how much a buyer pays above or below the base value, it changes every report\n"
        "- BEST PRICE sells every item to the buyer that pays the most for it\n"
        "  The best buyer depends on the amount: every sale saturates a\n"
        "  buyer's demand, so for a bigger amount another buyer can pay\n"
        "  more. That is why the buyer may change while you raise it\n"
        f"- GOOD buyers add +{pct}% LB, EVIL buyers add +{pct}% BR")
    return items

def category_label(key: str) -> str:
    if key.startswith("W"):
        return weapon_types.data[int(key[1:])].upper()
    return key

def build_demand_table() -> str:
    rows = []
    for b in functions.get_sellable_buyers():
        cats = ", ".join(category_label(k) for k in functions.get_firm_interests(b))
        rows.append((buyers.name(b), cats))
    if not rows:
        return ""
    w = max(len(n) for n, _ in rows)
    out = "WHO BUYS WHAT\n"
    for n, c in rows:
        out += textwrap.fill(c, width=text_list.WIDTH, initial_indent=f"{n:<{w}}  ", subsequent_indent=" " * (w + 2)) + "\n"
    return out

def build_best_table() -> str:
    keys = ["W%d" % t for t in range(8)] + ["TCH", "CNTR", "MED", "CL"]
    rows = []
    for k in keys:
        if functions.get_sellable_buyers(k):
            b, f = functions.get_best_buyer(k)
            if f > 0:
                rows.append((category_label(k), buyers.name(b), f))
    if not rows:
        return ""
    out = "BEST BUYER PER CATEGORY\n"
    for c, n, f in rows:
        out += f"{c:<5} {n:<20} {f - 1:+.0%}\n"
    return out

def build_text() -> str:
    return text_list.format_list("MARKET LEGEND", build_items(), "NO BUYERS", numbered=False) + "\n" + "-" * text_list.WIDTH + "\n" + build_best_table() + "-" * text_list.WIDTH + "\n" + build_demand_table()

#mandatory
msg = [
    lambda: build_text()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
