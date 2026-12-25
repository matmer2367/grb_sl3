from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

# Act 3: the rebel frees the squad operative. The player decides who plays on.
step = 0

STORY = [
    "The lead was true. In a Skell Tech facility a person is held that everyone calls the operative.\n"
    "The cell, the rebel and the plan he built for weeks: tonight it all comes together.",
    "The gates open from inside, a signal at the right second, a door that was not locked well enough.\n"
    "In a cold cell sits a soldier with the face of a man he knows from every mirror.",
    "Two persons stand face to face, and both understand. One was the weapon, the other the one it forgot.\n"
    "They leave together, through a tunnel the resistance dug, with Skell Tech behind them.",
    "THE OPERATIVE IS FREE.\n"
    "The resistance gives him a gift for the road: medicine and materials.\n"
    "Now you decide who plays on."
]

END_TEXT = (
    "THE OPERATIVE RECEIVES MED +400, CL +200, CNTR +200, TCH +200."
)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step >= STORY.__len__() - 1:
            step = 0
            functions.rebel_finale_apply()
            self.next_prompt_id = "RMU_REBEL_SWITCH"
        else:
            step += 1
            self.next_prompt_id = "RMU_REBEL_FINALE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! THE FINALE !!!\n"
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
