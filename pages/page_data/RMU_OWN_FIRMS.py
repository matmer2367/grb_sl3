from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import own_firms as tf
from utils import text_list
from gamedata import buyers
from pages.bcolors import bcolors

selected = 0          # index of the selected own firm
offshore_mode = False  # founding location
last_action = ""
confirm_shutdown = False

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global last_action, offshore_mode, confirm_shutdown
        c = result.result
        self.next_prompt_id = "RMU_OWN_FIRMS"
        if c == "q":
            confirm_shutdown = False
            self.next_prompt_id = "RMU_MENUE"
            return
        if c == "f":
            self.next_prompt_id = "RMU_OWN_FIRMS_FEEDERS"
            return
        if c == "h":
            self.next_prompt_id = "RMU_OWN_FIRMS_HELP"
            return
        if c == "o":
            offshore_mode = not offshore_mode
            last_action = "FOUNDING LOCATION: " + ("OFFSHORE" if offshore_mode else "DOMESTIC")
        elif c in ("c", "t", "n", "m"):
            kind = {"c": "CL", "t": "TCH", "n": "CNTR", "m": "MED"}[c]
            why = functions.own_found(kind, offshore_mode)
            last_action = f"FOUNDED {tf.KINDS[kind][0]}" if not why else f"FOUNDING FAILED: {why}"
            if not why:
                functions.save_localdata_to_file()
        elif c == "e":
            ctl = functions.own_stock_firms()
            n = selected - len(localdata.own_firms)
            if n >= 0:
                last_action = functions.own_feed_stock_firm(ctl[n]) if n < len(ctl) else "NOTHING SELECTED"
                if not last_action.startswith(("NOT", "THIS")):
                    functions.save_localdata_to_file()
            else:
                last_action = functions.own_feed(selected)
        elif c == "x":
            if not localdata.own_firms:
                last_action = "NO FIRM TO SHUT DOWN"
            elif not confirm_shutdown:
                confirm_shutdown = True
                last_action = "PRESS [X] AGAIN TO SHUT DOWN THE SELECTED FIRM"
                return
            else:
                last_action = functions.own_shutdown(selected)
        if c != "x":
            confirm_shutdown = False
        else:
            confirm_shutdown = False

    def handleOptionInput(self, result: UserInputResult):
        global selected, confirm_shutdown
        n = result.result - 1
        if 0 <= n < len(localdata.own_firms) + len(functions.own_stock_firms()):
            selected = n
        confirm_shutdown = False
        self.next_prompt_id = "RMU_OWN_FIRMS"

    def handleStringInput(self, result: UserInputResult):
        self.next_prompt_id = "RMU_OWN_FIRMS"

    def on_next_prompt_id_changed(self):
        pass

def firm_str(i: int, f: dict) -> str:
    t = functions.own_input_type(f)
    need = functions.own_need(f)
    ext = len(functions.own_external_firms(f))
    mark = ">" if i == selected else " "
    loc = "OFFSHORE" if f["offshore"] else "DOMESTIC"
    make = f["size"] * tf.PROD_RATE * (tf.OFFSHORE_PROD_MULT if f["offshore"] else 1) * f["share"] / 100
    return (f"{mark}{bcolors.YELLOW}{i+1}{bcolors.ENDC}. {f['name']} ({loc})   {f['last']}\n"
            f"     SIZE {f['size']:.0f}/{functions.own_max_size(f):.0f}   SHARE {f['share']}%   CAPITAL {f['capital']:.0f} BR\n"
            f"     EATS   {need:.0f} {t}/REPORT   (STORED {f['pool']:.0f}, FED BY {ext} OTHER FIRMS)\n"
            f"     MAKES  ~{make:.0f} {f['kind']}/REPORT\n")

def get_str() -> str:
    global selected
    ctl = functions.own_stock_firms()
    total = len(localdata.own_firms) + len(ctl)
    if selected >= total:
        selected = max(0, total - 1)
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    s = f"{bar}\n MY FIRMS: {len(localdata.own_firms)}\n{bar}\n"
    if localdata.own_firms:
        s += f"\n{thin}\n".join(firm_str(i, f).rstrip("\n") for i, f in enumerate(localdata.own_firms)) + "\n"
    else:
        s += " YOU RUN NO FIRM OF YOUR OWN YET.\n"
    if ctl:
        s += f"{thin}\n OWNED THROUGH STOCKS ({tf.OWN_SHARE}%+), SELL BELOW AND THEY ARE NO LONGER YOURS\n"
        for j, b in enumerate(ctl):
            i = len(localdata.own_firms) + j
            mark = ">" if i == selected else " "
            pay = functions.price_to_str(functions.get_payout(b)) or "-"
            s += (f"{mark}{bcolors.YELLOW}{i+1}{bcolors.ENDC}. {buyers.name(b)}   SHARE {functions.get_shares(b)}%   "
                  f"SIZE {functions.get_firm_size(b):.0f}\n     PAYS YOU {pay}/REPORT   [E] FEEDS BR: THE FIRM GROWS\n")
    loc = "OFFSHORE" if offshore_mode else "DOMESTIC"
    if offshore_mode and not functions.own_offshore_available():
        loc += " (NO CONTACTS YET)"
    s += f"{bar}\n FOUNDING: {loc}   (FEE + START CAPITAL, IN BR)\n{bar}\n"
    for key, th in (("C", "CL"), ("N", "CNTR"), ("T", "TCH"), ("M", "MED")):
        name, inp = tf.KINDS[th][:2]
        fee, cap = functions.own_found_cost(th, offshore_mode)
        s += f" {bcolors.YELLOW}[{key}]{bcolors.ENDC} {name:<10} MAKES {th:<5} EATS {inp}   {fee}+{cap} BR\n"
    s += thin + "\n"
    s += " A FIRM ONLY GROWS WHILE ITS INPUT IS FED. CAPITAL ONLY KEEPS IT ALIVE.\n"
    if last_action:
        s += f" {bcolors.YELLOW}>{bcolors.ENDC} {last_action}\n"
    s += bar
    return s

#mandatory
msg = [
    lambda: get_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
        console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
        console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
        console_prompt.PromptKeyOption(30, "C", "FOUND CL"),
        console_prompt.PromptKeyOption(31, "T", "FOUND TCH"),
        console_prompt.PromptKeyOption(32, "N", "FOUND CNTR"),
        console_prompt.PromptKeyOption(37, "M", "FOUND MED"),
        console_prompt.PromptKeyOption(33, "O", "OFFSHORE"),
        console_prompt.PromptKeyOption(34, "E", "FEED"),
        console_prompt.PromptKeyOption(35, "X", "SHUT DOWN"),
        console_prompt.PromptKeyOption(38, "F", "FEEDERS"),
        console_prompt.PromptKeyOption(36, "H", "HELP"),
    ],
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(1, 99)] + [userInput.CharCondition(k) for k in "ctnmoexhf"]}
