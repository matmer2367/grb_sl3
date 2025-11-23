import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors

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

#mandatory
msg = [
    lambda:
        "----------RULES---------\n"
        "- When character dies, game is over and you have to start again\n"
        "- Only permitted Classes are Panther\n"
        "- Player will report his death only, when he dies from shots or explosions\n"
        "- No Timeskips\n"
        "- No Fasttravels\n"
        "---SCORE PER KILLTYPE---\n"
        "- KILLING BY CAR RUN OVER: 400000 SCORE\n"
        "- KILLING BY EXPLOSIONS: 100000 SCORE\n"
        "- HEADSHOT HIGH CALIBER (SSG): 19000 SCORE\n"
        "- HEADSHOT LOW CALIBER (HFW): 4000 SCORE\n"
        "- KNIFE KILLS (KARAMBIT): 1200 SCORE"
        "- KNIFE KILLS (NORMAL KNIFE): 400 SCORE\n"
        "- DISARM AND KNOCKOUT: 300 SCORE\n"
        "- TRANSPORT OF DEAD TO NEXT BIWAK: -330 SCORE\n"
        "- TRANSPORT OF K.O TO NEXT BIWAK: -550 SCORE\n"
        "- HAVING MERCY AT MOMENT OF KILL: -1500 SCORE\n"
        "- GETTING INJURED LIGHT: -3000 SCORE\n"
        "- GETTING SHOT (PER SHOT): -4000 SCORE\n"
        "- GETTING INJURED MIDDLE: -4000 SCORE\n"
        "- GETTING KILLED: -14000 SCORE\n"
        "- GETTING INJURED HEAVY: -18000 SCORE\n"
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