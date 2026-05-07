from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from ..bcolors import bcolors
import localdata
from gamedata import teams

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_job_requirements_str():
    str = ""
    for v in functions.data_iterate_set(teams.data, teams.R_LENGTH):
        name = v[teams.C_NAME]
        req_str = v[teams.C_REQ_TEXT]
        str += f"[{name}]:\n\t{req_str}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_job_requirements_str()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}