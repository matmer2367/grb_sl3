from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            from . import RMU_REBEL_SWITCH
            RMU_REBEL_SWITCH.prepare_region_ask()
            localdata.switch_pending = True   # after the report the switch goes on with the region question
            self.next_prompt_id = "RMU_MARKET"
        elif result.result == "q":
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
        "STOCK MARKET FIRST\n"
        "-----------------------------\n"
        "THE ITEMS OF A CHARACTER DO NOT MOVE TO THE OTHER ONE.\n"
        "DO ONE LAST STOCK MARKET NOW: SELL EVERYTHING YOU WANT TO KEEP VALUE FROM.\n"
        "AFTER THE REPORT THE SWITCH CONTINUES.\n"
        "(LEAVING THE MARKET PAGE WITH [q] CANCELS THE SWITCH)"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.PromptKeyOption(4, "Q", "CANCEL SWITCH")
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c"), userInput.CharCondition("q")]}
