
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
from . import NUMBER_IN_NEW, NUMBER_IN_OLD

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "NUMBER_IN_OLD"
            NUMBER_IN_OLD.keyword = "CREDITS"
            NUMBER_IN_NEW.keyword = "CREDITS"
            NUMBER_IN_OLD.next_prompt = "SERVICE_BIWAK_UNLOAD_MESSAGE"
            NUMBER_IN_NEW.next_prompt = "SERVICE_BIWAK_UNLOAD_RESULT_FINAL"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "-----------------------------------------------------\n"
        "WELKOME TO THE BIWAK STATION SERVICE\n"
        "------------------------------------------------------\n"
        "What would you like to do?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[UNLOAD FINDINGS]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}