from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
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
        "NO ORGANISATION TAKES YOU IN (YET)\n"
        "......\n"
        "Nobody knows enough about you. You keep fighting on your own and stay out of Skell Tech's sight.\n"
        "Your old teams are gone. Rumour has it that secret groups only take in those who have made a\n"
        "name for themselves as a hunter (MLK) or a shadow (AS). Keep building that reputation.\n"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
