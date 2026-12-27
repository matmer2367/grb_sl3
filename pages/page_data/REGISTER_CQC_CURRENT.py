from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from ..bcolors import bcolors

# MLK gained per CQC kill (direct, not split by PK)
MLK_PER_CQC_KILL = 10
# in the squad phase a CQC kill is brutal work for the squads and gives BR instead
BR_PER_CQC_KILL_SQUAD = 70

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
        cqc_surplus = result.result - localdata.cqc_current
        localdata.cqc_current = result.result
        localdata.cqc_surplus = cqc_surplus
        if localdata.squad_phase:
            functions.add_score_surplus("BR", cqc_surplus * BR_PER_CQC_KILL_SQUAD, "CQC KILLS")
        else:
            functions.add_score_surplus("MLK", cqc_surplus * MLK_PER_CQC_KILL, "CQC KILLS")
        self.next_prompt_id = "REGISTER_HEADSHOTS_CURRENT"

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of CQC kills currently?"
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
