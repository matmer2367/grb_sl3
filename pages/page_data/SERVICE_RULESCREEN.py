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
        "- Only Permitted type of vehicle at Biwak is Motorcycle of any type\n"
        "- No Timeskips\n"
        "- No Fasttravels\n"
        "--------IF KILLED AT FIRST PLAYTROUGH-----------\n"
        "0. No Reporting or change of clothes necessary. Just do this:\n"
        "1. Open the map\n"
        "2. go to a biwak in SINKING COUNTRY or FEN BOG\n"
        "3. Open your biwak tent\n"
        "4. Go into armory screen and unequip every Weapon and clothing you have and equip the weakest you currently have\n"
        "5. Go into the biwak shop and sell everything you have\n"
        "6. Check in your inventory if you have still anything to throw away and thus make it happen\n"
        f"7. Go to Biwak shop and purchase a {bcolors.BLUE}HDF{bcolors.ENDC} model {bcolors.GREEN}M1911{bcolors.ENDC}\n"
        "8. Manually reset kills pivot in service screen\n"
        "9. Sleep until the nearest time below 12:00 am\n"
        "After that you are ready to continue your journey!\n"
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