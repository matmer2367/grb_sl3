import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            gamedata.shared.recreate_new_score_table()
            gamedata.shared.set_old_score(0)
            gamedata.shared.set_new_score(14000) # REF: RULESCREEN
            self.next_prompt_id = "SERVICE_BIWAK_UNLOAD_RESULT_FINAL"
            gamedata.shared.update_next_unlocking_changes()
        if result.result == 1:
            gamedata.shared.recreate_new_score_table()
            self.next_prompt_id = "SERVICE_BIWAK_UNLOAD_RESULT_FINAL"
            gamedata.shared.update_next_unlocking_changes()
            
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        "HEADQUARTER REPORT SCREEN\n"
        "------------------------------------------------------"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[THE CURRENT OPERATOR IS KILLED BY ENEMY FORCES]"),
            console_prompt.PromptNumeratedOption("[THE CURRENT OPERATOR DIED IN AN ACCIDENT]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}