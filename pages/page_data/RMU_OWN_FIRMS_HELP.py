from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
from gamedata import own_firms as tf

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

# EDIT THE TEXTS HERE ONLY.
def build_items() -> list:
    return [
        "WHAT ARE MY FIRMS\n"
        f"- firms you found and own: you hold {tf.OWN_SHARE}% of the shares\n"
        "- each one lives on your BR (Brutality, the muscle behind the work) and makes one raw material for you in the background\n"
        "- CL FARM is cheap, CNTR HUB medium, TCH WORKS and MED CLINIC eat and cost a lot, because TCH and MED are valuable\n"
        "- the output goes into your report, the more of the firm you own, the more you get",
        "FEEDING\n"
        "- a firm eats its input every report, bigger firm = bigger hunger\n"
        "- you can feed it yourself with [E]; good firms you hold shares in pay part of it from their dividends\n"
        "- fed completely: the firm grows. Not fed: it shrinks slowly down to its minimum size",
        "MORE OUTPUT PER REPORT\n"
        f"- output per report = size x {tf.PROD_RATE} x your share, when the firm is fully fed\n"
        f"- fed completely, a firm grows by {tf.GROW} per report (start {tf.START_SIZE:.0f}, max {tf.MAX_SIZE:.0f}, offshore {tf.OFFSHORE_MAX_SIZE:.0f})\n"
        f"- keep it fully fed: it needs {tf.FEED_RATE} input per size point and report, feed with [E] in steps of {tf.FEED_STEP}, the pool holds {tf.POOL_MAX_REPORTS} reports of need\n"
        f"- good firms you hold shares in cover {int(tf.EXTERNAL_SHARE * 100)}% of the need each, see [F] for who feeds which firm\n"
        "- the feeding firms sell more through this extra demand and trade, so they grow too\n"
        f"- offshore firms make {tf.OFFSHORE_PROD_MULT}x as much and grow bigger\n"
        f"- keep {tf.OWN_SHARE}% or more of the shares, below that the output is lost",
        "OWNED THROUGH STOCKS\n"
        f"- a good firm in which you hold {tf.OWN_SHARE}% or more of the shares also counts as yours\n"
        "- it shows up in the list, [E] feeds it BR and the firm grows, so it pays you more dividends\n"
        f"- sell down below {tf.OWN_SHARE}% and it is no longer yours (the growth stays in the firm)",
        "CAPITAL\n"
        "- the start capital only keeps the firm alive, it never makes it grow\n"
        "- when it is used up and nothing feeds the firm, it makes next to nothing",
        "FOUNDING AND SHUTTING DOWN\n"
        f"- founding costs a fee in BR plus start capital, one firm per type and place\n"
        "- [O] switches to offshore: needs offshore contacts, costs more, but grows bigger and makes more\n"
        "- [X] twice shuts a firm down, the rest of its capital comes back as BR",
    ]

def build_text() -> str:
    return text_list.format_list("MY FIRMS HELP", build_items(), "NO HELP AVAILABLE", numbered=False, show_count=False)

msg = [lambda: build_text()]
message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[console_prompt.templates.PromptKeyOptionsTemplate.QUIT],
)

initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
