from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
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
        "!!! OPERATOR DIED !!!\n"
        ".................\n"
        "ARE YOU SURE YOUR OPERATOR DIED?\n"
        "You will pay with MED. Otherwise your savefile will be reset.\n"
        ".................\n"
        "ARE YOU SURE?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage("ARE YOU SURE?"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
