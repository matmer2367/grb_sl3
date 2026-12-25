from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            # start screen loads the fresh state
            self.next_prompt_id = "RMU_ENTRY"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def _msg():
    return "SAVE DATA HAS BEEN RESET.\n......\nPRESS C TO START A NEW GAME"

#mandatory
msg = [_msg]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage("..."),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
