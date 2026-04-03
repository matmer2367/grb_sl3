import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors
from . import REPORT_OUTPOST_CLEAR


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
    lambda:
        "------------------------------------------------------\n"
        "THANK YOU FOR REPORTING TO CENTRAL\n"
        f"Added points: [{REPORT_OUTPOST_CLEAR.neutralized_amount} * {REPORT_OUTPOST_CLEAR.points_per_neutralized}]\n"
        f"+ {bcolors.GREEN}[{REPORT_OUTPOST_CLEAR.neutralized_amount*REPORT_OUTPOST_CLEAR.points_per_neutralized}]{bcolors.ENDC} BUFFER SCORE\n"
        "------------------------------------------------------\n"
        "NOTICE: NEXT UNLOCKINGS BE APPLIED AT NEXT BIWAK STATION"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}