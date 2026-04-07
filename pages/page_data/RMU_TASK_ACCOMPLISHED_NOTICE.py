from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import gamedata
from ..bcolors import bcolors

total_score_display = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            gamedata.shared.save_to_file("./save_data.json")
            self.next_prompt_id = "RMU_TASK"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        f"NOTICE\n"
        "...........\n"
        "You have accomplished all tasks. Your reward has been applied to your Buffer score\n"
        "...........\n"
        f"+ {bcolors.GREEN}[{total_score_display}]{bcolors.ENDC}\n"
        f"BUFFER TOTAL: {bcolors.GREEN}[{gamedata.shared.get_buffer_score()}]{bcolors.ENDC}\n"
        "...........\n"
        "PRESS CONTINUE TO RETURN"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}