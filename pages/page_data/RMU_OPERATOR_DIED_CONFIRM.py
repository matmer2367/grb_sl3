from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions, localdata
from ..bcolors import bcolors
from . import RMU_REGION_ASK

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            if localdata.rebel_active:
                # the rebel dies where he is: no region question, no revive price
                self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
                return
            # first ask where the player is, the death screen then tells him where to teleport
            RMU_REGION_ASK.title = "RESPAWN"
            RMU_REGION_ASK.pr.color = bcolors.RED   # death: red
            RMU_REGION_ASK.on_done = lambda: "RMU_OPERATOR_DIED_MAIN"
            RMU_REGION_ASK.cancellable = False
            self.next_prompt_id = "RMU_REGION_ASK"
        if result.result == "n":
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
        f"{functions.get_score_overview_death_screen_string()}\n"
        "!!! OPERATOR DIED !!!\n"
        ".................\n"
        "ARE YOU SURE YOUR OPERATOR DIED?\n"
        f"{'' if localdata.rebel_active else 'You will pay MED:240. Otherwise your savefile will be reset.' + chr(10)}"
        ".................\n"
        "ARE YOU SURE?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("ARE YOU SURE?"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
