from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import scoretypes
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_EXIT_MESSAGE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "RMU_REPORT"
        if result.result == 1:
            self.next_prompt_id = "RMU_SERVICES"
        if result.result == 2:
            self.next_prompt_id = "RMU_TASK"    
        if result.result == 3:
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_score_table():
    str = ""
    for i in range(scoretypes.data.__len__()//scoretypes.R_LENGTH):
        name = scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_NAME]
        if scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_PER_ROUND_VALID]:
            continue
        str += f"{name}: 000000\n"
    return str

#mandatory
msg = [recieve_current_score_table]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[REPORT]"),
            console_prompt.PromptNumeratedOption("[SERVICES]"),
            console_prompt.PromptNumeratedOption("[TASK]"),
            console_prompt.PromptNumeratedOption("[EXIT GAME]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}