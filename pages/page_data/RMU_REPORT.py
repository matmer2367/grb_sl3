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
            self.next_prompt_id = "NARRATIVE_DEAD"
            gamedata.shared.recreate_new_score_table()
            gamedata.shared.score_mechanism.killscore_controller.kc_manager.reset()
            gamedata.shared.score_mechanism.score_controller.reset()
            gamedata.shared.kill_amount_pivot_is_set = False
            gamedata.shared.update_next_unlocking_changes()
            gamedata.shared.save_to_file("./save_data.json")
            
    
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
            console_prompt.PromptNumeratedOption("[THE CURRENT OPERATOR IS DEAD]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}