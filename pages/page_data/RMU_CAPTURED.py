from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Story shown instead of a "new person" when the player dies after the Skell Tech raid while no organisation
# knows him yet (teams_destroyed, no squad phase). The player keeps his identity: he survived and was captured.
step = 0

# variant 0 / 1: first / second capture (the player survives), variant 2: final capture (real death)
variant = 0
STORIES = [
    [
        "I did not feel the impact. When I wake up, the light is cold and I am chained to a chair.\n"
        "Skell Tech soldiers around me. They don't know who they have caught,\n"
        "only that I am one of the fighters who slipped through their net after the raid.",

        "They take everything: weapons, gear, the intel in my pockets. Hours of questions.\n"
        "I give them nothing of value. And since nobody knows my name, nobody comes looking for me.\n"
        "That is what saves me. And what costs me, because they are not in a hurry.",

        "In the end it is a guard with a guilty conscience and a ring of keys who lets me out.\n"
        "I get away with my life, but without anything I owned. Back to the beginning,\n"
        "still on my own, still unknown. Next time I may not be that lucky.",
    ],
    [
        "The same cold light, the same chair. But this time they greet me by name:\n"
        "'You again.' They have my file now. They know I got away once.\n"
        "Nobody is going to look the other way a second time.",

        "The questions are harder, and they are no longer interested in secrets.\n"
        "They want to know who helped me out. I say nothing, and I lose track of the days.\n"
        "Nobody comes. The organisations out there still do not know I exist.",

        "A transport, a ditch, a burning truck. I do not know who attacked the convoy and I do not ask.\n"
        "I crawl away in the dark, empty-handed again. This was the last gift I will get.\n"
        "If they catch me a third time, nobody will be left to open the door.",
    ],
    [
        "I wake up in the same place. This time nobody asks me anything.\n"
        "They know who I am, and the file on me is thick. The guard with the keys is gone.",

        "No convoy, no rescue, no one who knows my name outside these walls.\n"
        "I wanted to be known, to be taken in by those who fight in secret.\n"
        "Now I am only known to the people who wanted me dead.",

        "They do not make a show of it. A door, a corridor, a light that goes out.\n"
        "Operator 2040 is erased from the books of Skell Tech. Somewhere a new face\n"
        "will take up the fight, without my name and without what I know.",
    ],
]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step == STORIES[variant].__len__() - 1:
            step = 0
            # continues with the normal steps after a death (pivots were prepared by RMU_OPERATOR_DIED_MAIN)
            self.next_prompt_id = "REGISTER_KILLS_PIVOT"
        else:
            step += 1
            self.next_prompt_id = "RMU_CAPTURED"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! CAPTURED !!!\n"
        "......\n"
        f"{STORIES[variant][step]}\n"
        "......\n"
        f"({step+1}/{STORIES[variant].__len__()})"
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
