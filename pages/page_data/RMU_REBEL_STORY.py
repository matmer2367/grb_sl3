from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Story of the awakening (once, at a very high CV): a civilian wakes up from the brainwashing.
step = 0

STORY = [
    "My name, my face, the missions: for a moment nothing of it feels like mine.\n"
    "Somewhere in the noise of the island a voice stirs. It does not belong to the operative everybody knows.",

    "Not far from the soldier there is a civilian, one of many whom Skell Tech's conditioning once broke.\n"
    "A street, a family, a life before the drones: the memories come back. And the memory of being used.",

    "The civilian wakes up angry. No squad, no orders. Only a pistol, a few friends among the oppressed\n"
    "and the knowledge of how the machine works from the inside.",

    "The civilian will fight differently: close, personal and without the rules of the operative.\n"
    "Who is taken alive can tell where the others are kept.",

    "YOU CAN NOW PLAY TWO CHARACTERS: THE SQUAD OPERATIVE AND THE REBEL CIVILIAN.\n"
    "You can switch between the squad operative and the rebel civilian at any time in the menu ([w]).\n"
    "Both stories go on in parallel. The operative stays frozen while the rebel is played.",
]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step >= STORY.__len__() - 1:
            step = 0
            self.next_prompt_id = "RMU_REBEL_SWITCH"
        else:
            step += 1
            self.next_prompt_id = "RMU_REBEL_STORY"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! THE CIVILIAN WAKES UP !!!\n"
        "......\n"
        f"{STORY[step]}\n"
        "......\n"
        f"({step+1}/{STORY.__len__()})"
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
