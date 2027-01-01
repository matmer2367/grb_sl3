from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Shown once when a NoTeam player with enough CL dies before the Skell Tech raid: he is not killed but
# stripped of his clothes and abandoned on a small island (Sector 1/2/3). Pivots were prepared by RMU_OPERATOR_DIED_MAIN.
step = 0

STORIES = [
    "I should be dead. Instead I wake up in a cell that smells of salt and diesel.\n"
    "Voices behind the door, laughing. They have been watching me for weeks,\n"
    "the ghost who never got caught. Today a ghost got caught.",

    "They take a third of everything I gathered and split it among themselves like a joke.\n"
    "'Master infiltrator,' one of them says, and the others howl. 'All that skill, all that patience,\n"
    "and one shotgun was enough.' Whatever name I made for myself is torn up in front of me.",

    "They strip me of my clothes and my gear. No reputation, no rank, nothing.\n"
    "A boat at night, a small island far from the mainland. They drop me in the shallows.\n"
    "'Crawl back if you can,' they call out. Nobody believes that I can.",

    "My gear is gone. On the island I build a suppressor out of scrap and red insulating tape\n"
    "and dig an old M1911 out of the sand. It shoots quietly, as long as I take care of it.\n"
    "I call it Promise: the promise that I will make this right.",
]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step == STORIES.__len__() - 1:
            step = 0
            self.next_prompt_id = "REGISTER_KILLS_PIVOT"
        else:
            step += 1
            self.next_prompt_id = "RMU_EXILED"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! EXILED !!!\n"
        "......\n"
        f"{STORIES[step]}\n"
        "......\n"
        f"({step+1}/{STORIES.__len__()})"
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
