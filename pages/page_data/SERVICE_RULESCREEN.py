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
        "- Only permitted Classes are Panther\n"
        "- Player will report his death only, when he dies from shots or explosions\n"
        "- Only permitted type of vehicle at 0 Scorepoints at Biwak is Motorcycle of any type\n"
        "- No spawning of helicopters or tank vehicles at biwaks is allowed\n"
        "- Spawning of ground Vehicles are allowed at 5000 scorepoints\n"
        "- Killing of already reported stationed or patrouling soldiers is permitted\n"
        "- No reporting of already killed stationed or patrouling soldiers is valid\n"
        "- Bot Teammates always copy skin of player\n"
        "- Buying of permitted weapontype is also permitted, if player has same amount of score as pricetag (playerscore >= pricetag)\n"
        "- If you start next playtrough and see marked as dead is true, then immediately report operator as dead\n"
        "- If in cold area, and you have Operational Cyre G4, you can equip Bodark Coat\n"
        "- No Timeskips during daylight allowed\n"
        "- No Fasttravels\n"
        "- If killed due to bugs (example: grab enemy button did not appear, stuck in movement), death does not count\n"
        "- The only type of quests that are allowed are fraction quests (Green)\n"
        "- selling of already buyed weapons as biwak score points is not permitted (Tip: mark as favourite)"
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