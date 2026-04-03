import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from pages.page_data import CHANGES_COSMETIC
from ..bcolors import bcolors
from . import CHANGES_WEAPONS, CHANGES_GENERAL_RULES, SERVICE_BIWAK_REGISTER_KILLS_PIVOT

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "SERVICE_BIWAK_MAIN_PRE_PROMPT"
        if result.result == 1:
            self.next_prompt_id = "CHANGES_COSMETIC"
            gamedata.shared.update_next_unlocking_changes()
            CHANGES_COSMETIC.prev_id = "RMU_SERVICES"
            CHANGES_WEAPONS.prev_id = "CHANGES_COSMETIC"
            CHANGES_GENERAL_RULES.next_id = "RMU_MENUE"
        if result.result == 2:
            self.next_prompt_id = "SERVICE_RULESCREEN"
        if result.result == 3:
            self.next_prompt_id = "SERVICE_STORY"
        if result.result == 4:
            self.next_prompt_id = "SERVICE_BIWAK_REGISTER_KILLS_PIVOT"
            SERVICE_BIWAK_REGISTER_KILLS_PIVOT.next_id = "RMU_SERVICES"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "...........\n"
        "BIWAK SERVICE SCREEN\n"
        "...........\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[BIWAK SERVICE]"),
            console_prompt.PromptNumeratedOption("[UNLOCKINGS]"),
            console_prompt.PromptNumeratedOption("[RECIEVE RULES]"),
            console_prompt.PromptNumeratedOption("[READ STORY]"),
            console_prompt.PromptNumeratedOption("[SET NEW KILLS PIVOT]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}