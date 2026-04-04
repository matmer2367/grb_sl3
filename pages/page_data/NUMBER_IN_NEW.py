import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors
from . import SERVICE_BIWAK_UNLOAD_RESULT_FINAL

next_prompt = ""
new_number = 0
keyword = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        pass

    def handleOptionInput(self, result: UserInputResult):
        global new_number, buffer_score_memorized
        new_number = result.result
        self.next_prompt_id = next_prompt
        SERVICE_BIWAK_UNLOAD_RESULT_FINAL.memorized_buffer_score = gamedata.shared.get_buffer_score()
        gamedata.shared.set_new_score(new_number)
        gamedata.shared.update_next_unlocking_changes()
        gamedata.shared.reset_buffer_score()
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
message = lambda: f"Type in how many {keyword} you have now:"

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "CREDITS COUNTER",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}