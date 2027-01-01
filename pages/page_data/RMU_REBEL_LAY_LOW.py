from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions, localdata

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            functions.rebel_lay_low()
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
        "!!! LAY LOW !!!\n"
        ".................\n"
        "Too many kills and cleared outposts in a short time make Skell Tech\n"
        "notice you. Only time makes them forget.\n"
        "Go to a bivouac and SKIP TIME there (see the rules for the allowed hours).\n"
        "At least ONE FULL DAY must pass, otherwise it has no effect.\n"
        ".................\n"
        "HAVE YOU SKIPPED AT LEAST ONE DAY IN A BIVOUAC?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("HAVE YOU SKIPPED AT LEAST ONE DAY?"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
