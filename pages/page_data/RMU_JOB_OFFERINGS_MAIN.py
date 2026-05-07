from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from ..bcolors import bcolors
import localdata
from gamedata import teams

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "h":
            self.next_prompt_id = "RMU_JOB_OFFERINGS_REQUIREMENTS_VIEW"
        if result.result == "r":
            localdata.current_team_id = teams.NO_TEAM
            localdata.job_offerings_notification = False
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if localdata.job_offerings.__len__() > 0 and localdata.job_offerings.__len__() // localdata.JOB_OFFERINGS_R_LENGTH > result.result:
            localdata.current_team_id = localdata.job_offerings[result.result*localdata.JOB_OFFERINGS_R_LENGTH+localdata.JOB_OFFERINGS_C_ID]
            localdata.job_offerings_notification = False
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()
            self.next_prompt_id = "RMU_MENUE"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_job_offerings_options():
    str = ""
    for i in functions.data_iterate_index(localdata.job_offerings, localdata.JOB_OFFERINGS_R_LENGTH):
        name = localdata.job_offerings[i+localdata.JOB_OFFERINGS_C_NAME]
        str += f"[{i//localdata.JOB_OFFERINGS_R_LENGTH}] {name}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_job_offerings_options()}\n"
        "[h]: SEE JOB REQUIREMENTS LIST"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT_JOB,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_OPTION
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999), userInput.CharCondition("h")]}