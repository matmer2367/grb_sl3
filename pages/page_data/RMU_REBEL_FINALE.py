from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import random
import functions
import localdata
from gamedata import rebel_story
from ..bcolors import bcolors
from . import RMU_REGION_ASK, RMU_TELEPORT_NOTICE, RMU_WORLD_CHANGE_NOTICE, REGISTER_KILLS_PIVOT, REGISTER_HEADSHOTS_PIVOT

# Act 3: the rebel takes the depot and founds a new squad. Afterwards he is retired and the operator is played again.
step = 0

VARIANT = random.randrange(len(rebel_story.FINALE))
SPEC = None   # the squad that is founded (generated once per finale, so the story can name it)

def spec() -> dict:
    global SPEC
    if SPEC is None:
        SPEC = functions.generate_squad()
    return SPEC

def retire_and_return() -> str:
    '''After the region is known: the rebel is retired, the operator continues.'''
    operative_gone = not localdata.rebel_stash  # the operator died before: a new person follows
    old_unlockings = list(localdata.unlockings)
    functions.rebel_retire()
    functions.ask_counters_again()   # the new / restored person must not count what the rebel did
    if operative_gone:
        # a new person starts like after a death: the counters are entered first, then the weapons
        localdata.weapons_instruction_pending = True
        REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
        REGISTER_HEADSHOTS_PIVOT.next_id = "RMU_OPERATOR_DIED_WEAPONS"
        RMU_TELEPORT_NOTICE.next_id = "REGISTER_KILLS_PIVOT"
    else:
        functions.ask_counters_again()
        RMU_TELEPORT_NOTICE.next_id = "REGISTER_KILLS_PIVOT"
    return RMU_WORLD_CHANGE_NOTICE.route(old_unlockings, "RMU_TELEPORT_NOTICE")

def story() -> list:
    '''The paragraphs of the chosen variant, with the genders filled in.'''
    op_gender = functions.current_person_gender_text((localdata.rebel_stash or {}).get("unlocking_scoretable"))
    return rebel_story.fill(rebel_story.FINALE[VARIANT], functions.current_person_gender_text(), op_gender, spec()["name"])

def end_text() -> str:
    return (f"A NEW SQUAD IS FOUNDED: {spec()['name'].upper()}.\n"
            f"JOIN REQUIREMENT: {', '.join(f'{c}:{t}' for c, t in zip(spec()['codes'], spec()['thr']))}\n"
            + ("THE REBEL IS NOT PLAYED ANY MORE. A NEW PERSON JOINS THE NEW SQUAD."
               if not localdata.rebel_stash else
               "THE REBEL IS NOT PLAYED ANY MORE. YOU CONTINUE WITH THE OPERATOR."))

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step, VARIANT, SPEC
        if result.result != "c":
            return
        if step >= len(story()) - 1:
            step = 0
            VARIANT = random.randrange(len(rebel_story.FINALE))
            functions.rebel_finale_apply(spec())
            SPEC = None
            RMU_REGION_ASK.title = "BACK TO THE OPERATOR"
            RMU_REGION_ASK.pr.color = bcolors.PURPLE
            RMU_REGION_ASK.on_done = retire_and_return
            RMU_REGION_ASK.cancellable = False
            self.next_prompt_id = "RMU_REGION_ASK"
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
        + (end_text() + "\n" if step == len(story()) - 1 else "")
        + f"({step+1}/{len(story())})"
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
