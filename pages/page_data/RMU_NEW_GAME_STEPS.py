from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from .RMU_OPERATOR_DIED_MAIN import steps_text, backstory_text, next_backstory

# Brand new game: the start steps come before the kill stats and the weapon instruction.
next_id = "REGISTER_KILLS_PIVOT"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            next_backstory()
            self.next_prompt_id = next_id

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! NEW GAME !!!\n"
        ".................\n"
        f"{backstory_text()}"
        f"{steps_text()}"
        ".................\n"
        "PRESS CONTINUE"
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
