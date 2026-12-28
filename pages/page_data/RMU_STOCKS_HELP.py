from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
from gamedata import buyers
import functions

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_STOCKS"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

# Help for the stocks page. The basic entries are always there; the others appear after the first matching event.
# They explain the mechanics only: never the reason behind a rumor.
# EDIT THE TEXTS HERE ONLY.
def build_items() -> list:
    items = base_items()
    for topic in functions.localdata.help_unlocked:
        if topic in UNLOCKED:
            items.append(UNLOCKED[topic]())
    return items

UNLOCKED = {
    "raid": lambda: (
        "RAIDS AND BUYOUTS\n"
        "- Skell goes after small good firms that compete with it\n"
        "- raid: the firm is gone and your shares with it\n"
        "- buyout: the firm turns evil, you keep your shares, but Skell drains it until nothing is left\n"
        "- you may get an offer for your shares: accept or refuse (a refused firm is more likely to be raided later)"),
    "offshore": lambda: (
        "OFFSHORE FIRMS\n"
        "- good firms overseas, after the raids\n"
        "- Skell reaches them far less often"),
    "bankrupt": lambda: (
        "BANKRUPTCY\n"
        "- good firms can run into a crisis on their own, more often if nobody delivers to them for long\n"
        "- a crisis shrinks the firm every report, deliveries can offset it\n"
        "- a firm that shrinks too far goes bankrupt, its shares are worthless\n"
        "- a few reports later a new good firm replaces it\n"
        "- without your deliveries a healthy firm with the same products may become its substitute supplier, but only after some reports and only if it is not tied to a giant"),
    "giants": lambda: (
        "GIANT MOVES\n"
        "- rumors: a firm is cut off from transport for a while, or tied to Skell by a contract\n"
        "- you never learn the reason, whether pressure or choice\n"
        "- cut off: the firm is under pressure and more likely to fail\n"
        "- tied: the firm is protected from crises, but it sells cheaper and part of its growth goes to Skell"),
}

def base_items() -> list:
    return [
        "TABLE\n"
        "- SIZE: how big the firm is\n"
        "- PRICE: the firm's value now, it moves a little every report\n"
        "- CHANGE: price compared to the last report\n"
        "- STATUS: only shown when something is noticeable about a firm",
        "BUY AND SELL\n"
        "- [B] / [V] buys or sells 5% of the selected firm\n"
        "- the more of a firm you own, the more each further 1% costs\n"
        "- selling pays less than buying (spread)",
        "PAYOUT PER REPORT\n"
        "- paid after every report for the shares you own\n"
        "- dividend plus your share of what the firm earns by itself\n"
        "- paid in the scores the firm deals in",
        f"BIG FIRMS\n"
        f"- you can only hold a small minority (max {buyers.GIANT_MAX_SHARE}%)\n"
        "- their payout is paid in BR, and it is a lot for those few shares\n"
        f"- Skell and Sentinel swing up and down like other firms, but never below {round(buyers.GIANT_MIN_RATIO*100)}% of their start size\n"
        "- they grow faster the more active you are (BR, MLK, AS)\n"
        "- their size shapes the world: a big firm makes world changes (patrols, drones) come earlier, a shrunken one later",
        f"EMPLOYER\n"
        f"- over {buyers.MANAGER_SHARE}% of the firm you work for makes you its manager",
    ]

def build_text() -> str:
    return text_list.format_list("STOCKS HELP", build_items(), "NO HELP AVAILABLE", numbered=False)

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
