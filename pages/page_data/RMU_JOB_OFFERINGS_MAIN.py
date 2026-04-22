from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from gamedata import teams

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_job_offerings_options():
    str = ""
    dscore = localdata.team_offerings
    drlen = localdata.TEAM_OFFERINGS_R_LENGTH
    dsize = dscore.__len__() // drlen

    for i in range(dsize):
        name = dscore[i*drlen+localdata.TEAM_OFFERINGS_NAME]
        str += f"[{i}] {name}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_job_offerings_options()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}