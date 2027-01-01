from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions

next_id = "RMU_MENUE"   # set by the caller

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            # notice only: the weapons registered for this character
            self.next_prompt_id = next_id
        if result.result == "r" and next_id == "RMU_MENUE":
            # back to the menu (e.g. to register the weapons there)
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def update_return_key() -> str:
    '''[r] is offered only when the player may go to the menu (a brand new person has to enter the pivots first).'''
    if "pr" in globals():
        visible = any(k.key == "R" for k in pr.key_options)
        if next_id == "RMU_MENUE" and not visible:
            pr.key_options.append(RETURN_KEY)
        elif next_id != "RMU_MENUE" and visible:
            pr.key_options[:] = [k for k in pr.key_options if k.key != "R"]
    return ""

RETURN_KEY = console_prompt.PromptKeyOption(4, "R", "RETURN TO MENU")

def character_info() -> str:
    '''Weapons block only if this character has registered weapons (a brand new person has none yet).'''
    if not any(localdata.loadout.values()):
        return "-----------------------------\n"
    from . import RMU_LOADOUT
    return (f"WEAPONS IN USE:\n-----------------------------\n{RMU_LOADOUT.loadout_text()}"
            "-----------------------------\n"
            "THESE ARE THE WEAPONS OF THIS CHARACTER.\nEQUIP THEM: BUY THEM AT THE WEAPON SHOP IN THE BIVOUAC SO YOU HAVE THEM AGAIN.")

#mandatory
msg = [
    lambda:
        f"{update_return_key()}"
        "CHARACTER SWITCHED\n"
        "-----------------------------\n"
        f"{functions.teleport_text()}\n"
        f"{character_info()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.PromptKeyOption(14, "C", "CONTINUE"),
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c"), userInput.CharCondition("r")]}
