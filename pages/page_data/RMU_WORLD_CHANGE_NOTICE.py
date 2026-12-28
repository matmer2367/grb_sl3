from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Set by route(): the world parameters to change and the page that follows.
next_id = "RMU_MENUE"
changes = []

def route(old_unlockings: list, target: str) -> str:
    '''Page to go to after a new person was set up: this notice if world parameters changed, else the target.'''
    import functions
    global next_id, changes
    changes = functions.world_param_changes(old_unlockings)
    if not changes:
        return target
    next_id = target
    return "RMU_WORLD_CHANGE_NOTICE"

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

def changes_text() -> str:
    return "".join(f"[{t.upper()}]: {o} -> {n}\n" for t, o, n in changes)

#mandatory
msg = [
    lambda:
        "!!! WORLD PARAMETERS CHANGED !!!\n"
        ".................\n"
        "Change these world parameters in the game BEFORE you sell your items:\n"
        f"{changes_text()}"
        ".................\n"
        "Apply them first, then continue with the steps.\n"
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
