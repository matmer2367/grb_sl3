from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            functions.reset_save_data()
            self.next_prompt_id = "RMU_RESET_SAVE_DONE"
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
        "!!! RESET SAVE DATA !!!\n"
        "......\n"
        "ALL SCORES, UNLOCKINGS, WEAPONS, TEAMMATES AND OUTPOSTS\n"
        "WILL BE RESET TO THE START STATE.\n"
        "THIS CANNOT BE UNDONE - NO BACKUP IS MADE.\n"
        "......\n"
        "REALLY RESET?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
