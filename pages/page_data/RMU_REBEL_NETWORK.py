from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import random
import functions
import localdata
from gamedata import rebel_story

# Act 2: the interrogated prisoners reveal resistance cells; the rebel joins one.
step = 0

VARIANT = random.randrange(len(rebel_story.NETWORK))

def story() -> list:
    '''The paragraphs of the chosen variant, with the genders filled in.'''
    op_gender = "MALE"
    return rebel_story.fill(rebel_story.NETWORK[VARIANT], functions.current_person_gender_text(), op_gender)

END_TEXT = (
    "NEW RULES: THE REBEL MAY NOW USE THE DRONE AND NIGHT VISION."
)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step, VARIANT
        if result.result != "c":
            return
        if step >= len(story()) - 1:
            step = 0
            VARIANT = random.randrange(len(rebel_story.NETWORK))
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
        f"{story()[step]}\n"
        "......\n"
        + (END_TEXT + "\n" if step == len(story()) - 1 else "")
        + f"({step+1}/{len(story())})"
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
