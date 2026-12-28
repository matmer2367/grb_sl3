from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from utils import text_list
from gamedata import teams
import functions

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "t":
            self.next_prompt_id = "RMU_TIPPS"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def recieve_current_rules_list():
    # rebuild from the unlockings, so changes to the rule texts show up without waiting for an entry/job/death event
    functions.update_rules_text()
    rules = localdata.current_rules_text
    drlen = localdata.RULES_TEXT_R_LENGTH
    items = [rules[i*drlen+localdata.RULES_TEXT_CONTENT] for i in range(rules.__len__() // drlen)]
    return text_list.format_list("ACTIVE RULES", items, "NO ACTIVE RULES")

#mandatory
msg = [
    lambda:
        f"{recieve_current_rules_list()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.PromptKeyOption(21, "T", "TIPPS")
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("t")]}
