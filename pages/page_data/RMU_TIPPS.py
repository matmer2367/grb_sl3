from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from utils import text_list
from gamedata import scoretypes, temporary_values, scoretypes_descriptions as sd

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_SEE_RULES"
        if result.result == "u":
            self.next_prompt_id = "RMU_TIPPS_UNLOCKS"
        if result.result == "j":
            self.next_prompt_id = "RMU_TIPPS_JOBS"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass


PLAY_TIPPS = [
    "Low equipment, no job: collect plants and items and clear stationed or patrolling soldiers.",
    "Good equipment, good job: circle through the map, loot chests at outposts or clear them, do missions (story, sidequests, any kind).",
    "CQC kills give 10 MLK each. Headshots and CQC kills raise PK, so more of your BR gain becomes MLK.",
    "Press U to see which scores unlock keys, items, cosmetics and team perks.",
    "Report without selling: open the market [BUY], leave the cart empty and press C. Then enter kills, CQC kills and headshots as usual.",
]

def market_tipps() -> list:
    from gamedata import buyers
    floor = round(buyers.GIANT_MIN_RATIO * 100)
    return [
        "FIRMS: price moves a little every report. [B] / [V] buys or sells 5% of a firm. The more you own, the more each further 1% costs, and selling pays less than buying.",
        "PAYOUT: after every report you get dividend plus your share of what the firm earns, paid in the scores the firm deals in. Over 80% of your employer makes you its manager.",
        f"BIG FIRMS (Skell, Sentinel): you can hold max {buyers.GIANT_MAX_SHARE}%, payout is in BR. They swing up and down like other firms, but never below {floor}% of their start size.",
        "ACTIVITY: the more BR, MLK and AS you show, the faster the big firms grow.",
        "WORLD: big firms make world changes (patrols, drones) come earlier, shrunken firms later. See the world levels in SEE SETTINGS.",
    ]

def score_name(code: str) -> str:
    d = scoretypes.data
    for i in range(d.__len__() // scoretypes.R_LENGTH):
        if d[i*scoretypes.R_LENGTH+scoretypes.C_CODE] == code:
            return d[i*scoretypes.R_LENGTH+scoretypes.C_NAME]
    # temporary values (e.g. PK) are no score types
    d = temporary_values.data
    for i in range(d.__len__() // temporary_values.R_LENGTH):
        if d[i*temporary_values.R_LENGTH+temporary_values.C_CODE] == code:
            return d[i*temporary_values.R_LENGTH+temporary_values.C_NAME]
    return code

def get_score_types_table() -> str:
    rows = []
    for i in range(sd.data.__len__() // sd.R_LENGTH):
        code = sd.data[i*sd.R_LENGTH+sd.C_CODE]
        rows.append([code, score_name(code), sd.data[i*sd.R_LENGTH+sd.C_EARNED_BY], sd.data[i*sd.R_LENGTH+sd.C_USED_FOR]])
    return text_list.format_table(["CODE", "NAME", "EARNED BY", "USED FOR"], rows, [4, 12, 32, 25], title="SCORE TYPES")

#mandatory
msg = [
    lambda: text_list.format_list("PLAYING TIPPS", PLAY_TIPPS, "NO TIPPS AVAILABLE", numbered=False, show_count=False)
        + "\n\n" + text_list.format_list("MARKET TIPPS", market_tipps(), "NO TIPPS AVAILABLE", numbered=False, show_count=False)
        + "\n\n" + get_score_types_table()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.PromptKeyOption(22, "U", "UNLOCK CONDITIONS"),
            console_prompt.PromptKeyOption(23, "J", "JOBS")
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("u"), userInput.CharCondition("j")]}