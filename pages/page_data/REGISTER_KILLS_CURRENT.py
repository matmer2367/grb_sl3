import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from ..bcolors import bcolors
from gamedata import scoretype_per_round_effects

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            from pages.page_data import RMU_MARKET
            RMU_MARKET.undo_sale()
            self.next_prompt_id = "RMU_MARKET"
            return
        if result.result == "c":
            self.next_prompt_id = "REGISTER_HEADSHOTS_CURRENT"

    def handleOptionInput(self, result: UserInputResult):
        localdata.kills_surplus = result.result - localdata.kills_current
        localdata.kills_current = result.result

        lib_score = functions.get_score_value("LB")
        as_surplus = localdata.kills_surplus*10
        functions.add_score_surplus("AS", scoretype_per_round_effects.data[2](lib_score, as_surplus), "KILLS")
        self.next_prompt_id = "REGISTER_CQC_CURRENT"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of kills currently?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999), userInput.CharCondition("r")]}