from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

# Act 2: the interrogated prisoners reveal resistance cells; the rebel joins one.
step = 0

STORY = [
    "The prisoners talk. Not all of them from fear: many wait for someone to ask the right question.\n"
    "Names, safe houses, a code word spoken in a baker's shop.",
    "A small cell of locals, hidden among the settlements, has watched him for weeks.\n"
    "They do not trust the soldier. But they trust the civilian who frees their people.",
    "They give him what the resistance can spare: a drone for scouting and night vision from a stolen Skell Tech crate.\n"
    "And a lead: somewhere a captured operative is held, one who still remembers the other side."
]

END_TEXT = (
    "NEW RULES: THE REBEL MAY NOW USE THE DRONE AND NIGHT VISION."
)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step >= STORY.__len__() - 1:
            step = 0
            functions.rebel_network_apply()
            self.next_prompt_id = "RMU_MENUE"
        else:
            step += 1
            self.next_prompt_id = "RMU_REBEL_NETWORK"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! THE NETWORK !!!\n"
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
