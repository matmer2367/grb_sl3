from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import random
import functions
import localdata
from gamedata import rebel_story

# Act 3: the rebel frees the squad operative. The player decides who plays on.
step = 0

VARIANT = random.randrange(len(rebel_story.FINALE))

def story() -> list:
    '''The paragraphs of the chosen variant, with the genders filled in.'''
    op_gender = functions.current_person_gender_text((localdata.rebel_stash or {}).get("unlocking_scoretable"))
    return rebel_story.fill(rebel_story.FINALE[VARIANT], functions.current_person_gender_text(), op_gender)

END_TEXT = (
    "THE OPERATIVE RECEIVES MED +400, CL +200, CNTR +200, TCH +200."
)

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step, VARIANT
        if result.result != "c":
            return
        if step >= len(story()) - 1:
            step = 0
            VARIANT = random.randrange(len(rebel_story.FINALE))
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
