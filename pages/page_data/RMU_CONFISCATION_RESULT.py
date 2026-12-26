from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

from utils import text_list
import functions
from .RMU_SELL_SUMMARY import score_name

# Set by the confiscation pages: [(weapon name, amount, score code, points per weapon)]
confiscated = []

def get_summary_str() -> str:
    bar = "=" * text_list.WIDTH
    thin = "-" * text_list.WIDTH
    text = f"{bar}\n CONFISCATION SUMMARY\n{bar}\n"

    text += "CONFISCATED WEAPONS:\n"
    if confiscated.__len__() == 0:
        text += "  (nothing confiscated)\n"
    totals = {}
    for name, amount, code, pts in confiscated:
        totals[code] = totals.get(code, 0) + pts * amount
        text += f"  {name}".ljust(40, ".") + f"x{amount}".ljust(6) + f"+{pts * amount} {code}\n"

    text += f"{thin}\nSCORE EARNED:\n"
    if totals.__len__() == 0:
        text += "  (no score earned)\n"
    for code, value in totals.items():
        text += f"  {score_name(code)} [{code}]".ljust(32, ".") + f"+{value}".rjust(8) + f"   (SURPLUS TOTAL: {functions.get_score_surplus_value(code)})\n"
    text += f"{thin}\nTHE POINTS ARE CREDITED WITH THE NEXT REPORT.\n{bar}"
    return text

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda: get_summary_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage("CONFISCATION SUMMARY"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
