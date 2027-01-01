from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

from utils import text_list
import functions
from .RMU_SELL_SUMMARY import score_name

# Set by RMU_OUTPOST_CLEAR: (outpost name, LB gained, next page id)
cleared = ("", 0, "RMU_MENUE")

def get_summary_str() -> str:
    bar = "=" * text_list.WIDTH
    name, value, _ = cleared
    return (f"{bar}\n OUTPOST CLEARED\n{bar}\n"
            f"  {name.upper()}\n"
            + f"  {score_name('LB')} [LB]".ljust(32, ".") + f"+{value}".rjust(8)
            + f"   (SURPLUS TOTAL: {functions.get_score_surplus_value('LB')})\n"
            f"THE POINTS ARE CREDITED WITH THE NEXT REPORT.\n{bar}")

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = cleared[2]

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
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("OUTPOST CLEARED"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
