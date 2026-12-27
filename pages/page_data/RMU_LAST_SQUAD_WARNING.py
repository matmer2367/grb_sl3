from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata

# Shown when the player joins the last squad that is still alive: warns about the consequences of a death.
next_id = "RMU_NEW_TEAMMATE_NOTIFY_INFO"   # set by the caller

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = next_id

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def consequence() -> str:
    if localdata.rebel_stash:
        return ("If this squad is wiped out, this operative is gone for good.\n"
                "No revive is paid. The rebel lives on and you continue as the rebel.\n")
    return ("If this squad is wiped out, this is the end of this person.\n"
            "No revive is possible, your savefile will be reset.\n")

#mandatory
msg = [
    lambda:
        "!!! LAST SQUAD !!!\n"
        "......\n"
        "YOU JOIN THE LAST SQUAD THAT IS STILL ALIVE.\n"
        "Every other squad has been wiped out by Skell Tech.\n"
        "......\n"
        f"{consequence()}"
        "......\n"
        "BE CAREFUL."
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
