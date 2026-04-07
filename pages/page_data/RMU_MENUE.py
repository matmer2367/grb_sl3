import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import gamedata
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
            gamedata.shared.save_to_file("./save_data.json")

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

#mandatory
msg = [
    lambda:
        f"Score: {gamedata.shared.get_score_total()}\n"
        "...........\n"
        f"headshots: {gamedata.shared.get_killcount_total()}\n"
        f"highscore: {gamedata.shared.get_highscore()}\n"
        "...........\n"
        f"Buffer: {gamedata.shared.get_buffer_score()}\n"
        f"Marked as dead: {gamedata.shared.marked_as_dead}\n"
        "...........\n"
        f"TASK LVL: {bcolors.CYAN}[{gamedata.shared.task_manager.current_lvl}]{bcolors.ENDC}"
]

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