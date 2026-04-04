import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
import timer
from ..bcolors import bcolors
from . import CHANGES_WEAPONS, CHANGES_GENERAL_RULES

memorized_buffer_score = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "CHANGES_WEAPONS"
            CHANGES_WEAPONS.prev_id = "SERVICE_BIWAK_UNLOAD_RESULT_FINAL"
            CHANGES_GENERAL_RULES.next_id = "SERVICE_BIWAK_MAIN"
            

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_cosmetics_changes() -> str:
    if gamedata.shared.unlocking_changes is None or gamedata.shared.unlocking_changes.cosmetics.__len__() == 0:
        return "THERE ARE NO COSMETIC CHANGES TO APPLY\n"
    res = ""
    for c in gamedata.shared.unlocking_changes.cosmetics:
        res += f"{c.get_message()}\n"
    return res

TIME_BONUS_DISPLAY_MULTIPLIER = 0
MULTIPLICATOR = 1

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        "WELKOME TO THE BIWAK STATION SERVICE\n"
        "------------------------------------------------------\n"
        "Thank you for your service.\n"
        "Gained Headquarter Armory strength:\n"
        "--ADD TOTAL----------------------------------------------------\n"
        f"  {bcolors.GREEN}[{gamedata.shared.score_mechanism.score_controller.recieve_delta()} * {gamedata.shared.score_mechanism.score_controller.delta_multiplicator}]{bcolors.ENDC} SELLED ITEMS\n"
        f"+ {bcolors.GREEN}[{memorized_buffer_score} * {gamedata.shared.score_mechanism.score_controller.delta_multiplicator}]{bcolors.ENDC} BUFFER SCORE\n"
        f"= {bcolors.GREEN}[{int((gamedata.shared.score_mechanism.score_controller.recieve_delta() + memorized_buffer_score)*gamedata.shared.score_mechanism.score_controller.delta_multiplicator)}]{bcolors.ENDC}\n"
        "------------------------------------------------------\n"
        f"TOTAL ARMORY CREDITS: {bcolors.CYAN}{gamedata.shared.get_score_total()}{bcolors.ENDC}\n"
        f"KILL SCORE TOTAL: {bcolors.CYAN}{gamedata.shared.get_killcount_score()}{bcolors.ENDC}\n"
        f"KILLS TOTAL: {bcolors.CYAN}{gamedata.shared.get_killcount_total()}{bcolors.ENDC}\n"
        "---COSMETICS CHANGES:---------------------------------\n"
        f"{get_cosmetics_changes()}"
        "------------------------------------------------------\n"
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