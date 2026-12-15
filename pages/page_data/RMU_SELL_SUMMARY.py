from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
from gamedata import scoretypes

# Filled by the sell page / the headshots page right before this screen is shown
sold_items = []     # [(item name, amount)]
earned = []         # [(score code, earned value, new total)]
kills_gained = 0
headshots_gained = 0
next_id = "RMU_MENUE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = next_id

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

def get_summary_str() -> str:
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    text = f"{bar}\n SELL SUMMARY\n{bar}\n"

    text += "SOLD ITEMS:\n"
    if sold_items.__len__() == 0:
        text += "  (nothing sold)\n"
    for name, amount in sold_items:
        text += f"  {name}".ljust(40, ".") + f"x{amount}\n"

    text += f"{thin}\nKILLS: {kills_gained:+d}   HEADSHOTS: {headshots_gained:+d}\n{thin}\n"

    text += "SCORE EARNED:\n"
    shown = [(c, e, t) for (c, e, t) in earned if e != 0]
    if shown.__len__() == 0:
        text += "  (no score earned)\n"
    for code, value, total in shown:
        sign = "+" if value > 0 else ""
        text += f"  {score_name(code)} [{code}]".ljust(32, ".") + f"{sign}{value}".rjust(8) + f"   (TOTAL: {total})\n"
    return text + bar

#mandatory
msg = [
    lambda: get_summary_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage("SELL SUMMARY"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
