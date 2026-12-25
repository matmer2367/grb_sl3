from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

# Act 1: Skell Tech hunts the deserter. He survives but loses resources.
step = 0

STORY = [
    "The liberated outposts did not go unnoticed. Skell Tech has a name for the deserter now,\n"
    "and it sends hunters, not soldiers: drones, trackers, a patrol that knows his habits.",
    "He hears them before he sees them. A night of running, of hiding in ditches and cellars.\n"
    "He is no operative. He is a civilian who has learned how a hunted man survives.",
    "They find the camp he left an hour ago, and burn what he could not carry.\n"
    "But they do not find him. Caution kept him alive."
]

END_TEXT = (
    "SKELL TECH DESTROYED HALF OF YOUR CL, CNTR AND TCH. YOU LIVE."
)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step >= STORY.__len__() - 1:
            step = 0
            functions.rebel_hunted_apply()
            self.next_prompt_id = "RMU_MENUE"
        else:
            step += 1
            self.next_prompt_id = "RMU_REBEL_HUNTED"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! THE HUNTED !!!\n"
        "......\n"
        f"{STORY[step]}\n"
        "......\n"
        + (END_TEXT + "\n" if step == STORY.__len__() - 1 else "")
        + f"({step+1}/{STORY.__len__()})"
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
