from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from ..bcolors import bcolors
import localdata
from gamedata import teams, squads

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE" if localdata.teams_destroyed else "RMU_JOB_OFFERINGS_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_job_requirements_str():
    str = ""
    if localdata.squad_phase:
        for i in range(squads.data.__len__() // squads.R_LENGTH):
            str += f"[{squads.data[i*squads.R_LENGTH+squads.C_NAME]}]:\n\t{squads.data[i*squads.R_LENGTH+squads.C_REQ_TEXT]}\n"
        return str
    if localdata.teams_destroyed:
        return ("All teams were wiped out by Skell Tech. There are no jobs until a new life begins\n"
                "or a secret organisation takes you in.\n"
                f"They only notice those with MLK:{squads.HIGH_SCORE_THRESHOLD} OR AS:{squads.HIGH_SCORE_THRESHOLD}.")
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