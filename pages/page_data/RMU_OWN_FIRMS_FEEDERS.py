from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import own_firms as tf
from gamedata import buyers
from pages.bcolors import bcolors
from pages.page_data import RMU_OWN_FIRMS

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_OWN_FIRMS"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def firm_block(f: dict) -> str:
    need = functions.own_need(f)
    feeders = functions.own_external_firms(f)
    per = tf.EXTERNAL_SHARE * need
    ext = per * len(feeders)
    pool = min(f["pool"], max(0.0, need - ext))
    cap = min(f["capital"], max(0.0, need - ext - pool))
    miss = max(0.0, need - ext - pool - cap)
    thin = "-" * 50
    s = f" {bcolors.YELLOW}{f['name']}{bcolors.ENDC}  EATS {need:.1f} BR PER REPORT\n"
    if feeders:
        s += f"   FED BY {len(feeders)} FIRMS ({per:.1f} BR EACH):\n"
        for b in feeders:
            s += f"   - {buyers.name(b):<18} YOUR SHARE {functions.get_shares(b):>3}%  FEEDS {per:.1f} BR  GROWTH +{per * tf.FEEDER_GROW:.1f}\n"
    else:
        s += "   NO FIRM FEEDS THIS ONE (BUY SHARES IN GOOD FIRMS)\n"
    s += f"   {'FROM FEEDING FIRMS':.<30} {ext:.1f}\n"
    s += f"   {'FROM INPUT STORAGE':.<30} {pool:.1f}\n"
    s += f"   {'FROM CAPITAL':.<30} {cap:.1f}\n"
    if miss > 0.05:
        s += f"   {'MISSING (FIRM SHRINKS)':.<30} {miss:.1f}\n"
    return s + thin + "\n"

def get_str() -> str:
    bar = "=" * 50
    s = bar + "\n MY FIRMS - WHO FEEDS WHOM\n" + bar + "\n"
    if not localdata.own_firms:
        s += " YOU HAVE NO FIRMS YET\n"
    else:
        s += firm_block(localdata.own_firms[min(RMU_OWN_FIRMS.selected, len(localdata.own_firms) - 1)])
    s += (f" A FEEDING FIRM SELLS MORE (MORE DEMAND, MORE TRADE) AND GROWS\n"
          f" {tf.FEEDER_GROW} GROWTH PER BR IT FEEDS. THE GROWTH RAISES ITS\n"
          " SIZE, STOCK PRICE AND YOUR DIVIDENDS.\n")
    return s + bar

msg = [lambda: get_str()]
message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[console_prompt.templates.PromptKeyOptionsTemplate.QUIT],
)

initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
