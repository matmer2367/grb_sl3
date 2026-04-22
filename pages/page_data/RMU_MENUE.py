from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from gamedata import teams

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_EXIT_MESSAGE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "RMU_STORE_MAIN"
        if result.result == 1:
            self.next_prompt_id = "RMU_COSMETIC_EQUIPMENT_MAIN"
        if result.result == 2:
            self.next_prompt_id = "RMU_SEE_SETTINGS_MAIN"
        if result.result == 3:
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"
        if result.result == 4:
            self.next_prompt_id = "RMU_SEE_RULES"
        if result.result == 5:
            self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
        if result.result == 6:
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_score_table():
    str = ""
    dscore = localdata.score
    drlen = localdata.SCORE_R_LENGTH
    dsize = dscore.__len__() // drlen

    for i in range(dsize):
        name = dscore[i*drlen+localdata.SCORE_C_TYPE_CODE]
        value = dscore[i*drlen+localdata.SCORE_C_NUM_VALUE]
        str += f"{name}:".ljust(6,".")+f"{value}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_score_table()}"
        "......\n"
        f"CURRENT TEAM: [{teams.data[localdata.current_team_id*teams.R_LENGTH+teams.C_NAME].upper()}]"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[STORE]"),
            console_prompt.PromptNumeratedOption("[COSMETIC & EQUIPMENT]"),
            console_prompt.PromptNumeratedOption("[SEE SETTINGS]"),
            console_prompt.PromptNumeratedOption("[JOBS OFFERINGS]"),
            console_prompt.PromptNumeratedOption("[SEE RULES]"),
            console_prompt.PromptNumeratedOption("[MY OPERATOR DIED]"),
            console_prompt.PromptNumeratedOption("[EXIT GAME]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}