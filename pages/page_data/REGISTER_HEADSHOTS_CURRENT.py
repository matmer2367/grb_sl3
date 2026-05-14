import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from ..bcolors import bcolors
from gamedata import scoretype_per_round_effects

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        localdata.headshots_surplus = result.result - localdata.headshots_current
        localdata.headshots_current = result.result

        lib_score = functions.get_score_value("LB")
        br_surplus = localdata.headshots_surplus*10
        functions.add_score_surplus("BR", scoretype_per_round_effects.data[5](lib_score, br_surplus))

        #finalize
        functions.reset_score_preound_valid()
        functions.add_surpluses_to_scores()
        functions.reset_score_surpluses()
        functions.compute_scores()
        functions.update_job_and_offerings()
        functions.unblock_unlockings()

        if localdata.current_teammates.__len__() > 0:
            localdata.current_teammates.clear()
            self.next_prompt_id = "RMU_NEW_TEAMMATE_NOTIFY_DEEQUIP"
        else:
            self.next_prompt_id = "RMU_MENUE"

        functions.save_localdata_to_file()

    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of headshot kills currently?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}