from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata

# Optional story after the raid (no squad yet): the player hears about the underground squads.
# It does not let him join; it only tells him that they exist and what they look for.
step = 0

def _story():
    return [
        "Weeks after the raid. In a dead drop I find a scrap of paper, a short note without a name:\n"
        "'Someone has been taking out Skell Tech patrols along the old roads. Was that you?'",

        "I did not answer. But a few days later a wounded fighter in the safe settlement\n"
        "talks to me anyway, as if he had been told where to find me. Over a bowl of soup he says\n"
        "that there are cells hidden among the civilians: hunters, couriers, archivists.",

        "They do not take in strangers, he says. I will have to earn that trust myself.\n"
        "He leaves before I can ask anything more. I should keep going and stay alive.",
    ]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step == _story().__len__() - 1:
            step = 0
            localdata.squad_hint_seen = True
            self.next_prompt_id = "RMU_MENUE"
        else:
            step += 1
            self.next_prompt_id = "RMU_SQUAD_HINT"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "!!! RUMOUR !!!\n"
        "......\n"
        f"{_story()[step]}\n"
        "......\n"
        f"({step+1}/{_story().__len__()})"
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
