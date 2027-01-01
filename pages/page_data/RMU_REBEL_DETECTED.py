import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions

# Story shown when the detection roll of a report hits the rebel (see functions.rebel_detection_roll):
# "arrest" (he survives, resources taken) or "execution" (his death is final). A story variant is rolled each time.
kind = "arrest"
next_id = "RMU_MENUE"
step = 0
variant = 0

STORIES = {
    "arrest": [
        [
            "At dawn I hear engines. Skell Tech found my bivouac.\n"
            "Too many dead soldiers, too many cleared outposts, somebody connected the dots.",
            "They drag me out of the tent. They take my gear, my clothes, everything I hid.\n"
            "Hours of questions, and I give them nothing.",
            "A guard who owes the resistance a favour lets me slip out at night.\n"
            "I get away, but with only half of what I had. Next time they will not hesitate.",
        ],
        [
            "A drone circles over my camp before I notice it. By the time I run, they are already there.\n"
            "Skell Tech tracked the trail of bodies straight to my bivouac.",
            "They search every bag and burn what they cannot carry.\n"
            "A cold cell, no names, no answers. They do not know how much I am worth.",
            "They underestimate me. A loose bar, a dark corridor, a fence.\n"
            "I am free again, but poorer. The next time they will have my file.",
        ],
        [
            "A patrol comes into my bivouac in the middle of the night. Someone sold me out for a bounty.\n"
            "I did not kill quietly enough.",
            "Gear gone, wounds treated just enough to keep me talking. I stay silent.\n"
            "They keep me for days, waiting for someone who would come for me.",
            "Nobody comes, so I take what I can on my own. A truck with a broken lock,\n"
            "the road in the dark. They will be more careful now. So must I.",
        ],
    ],
    "execution": [
        [
            "I wake up in the same cell as last time. But this time nobody asks anything.\n"
            "They found my bivouac again, with a thicker file than before.",
            "No favour, no loose bar, no convoy. Only a long corridor.\n"
            "I think of everyone I wanted to help. I wanted them to fight with me.",
            "A door, a light that goes out. The civilian is erased from the books of Skell Tech.\n"
            "Somewhere, someone else will stand up in his place.",
        ],
        [
            "Skell Tech does not take me alive a second time. They found my camp before sunrise,\n"
            "and the file on me is complete.",
            "They line me up with the others they caught. Nobody speaks.\n"
            "The trail of dead soldiers I left was my own signature.",
            "It is over quickly. Whoever comes after me will have to be quieter than I was.",
        ],
        [
            "They found my bivouac without a fight. They were already waiting inside.\n"
            "They said my name before I could say anything.",
            "No cell, no questions, no deal. This time I am not worth keeping.",
            "A gunshot at dawn. Skell Tech closes my file. The rebel is gone.",
        ],
    ],
}

def start(new_kind: str, then: str) -> None:
    '''Prepares the page for the next display (random story variant) and remembers where to continue.'''
    global kind, next_id, step, variant
    kind, next_id, step = new_kind, then, 0
    variant = random.randrange(STORIES[kind].__len__())

def text() -> str:
    body = STORIES[kind][variant][step]
    last = step == STORIES[kind][variant].__len__() - 1
    tip = ""
    if last and kind == "arrest":
        tip = "\n.................\nSKIP AT LEAST ONE DAY IN A BIVOUAC TO LAY LOW AND CONFIRM IT WITH [LAY LOW] IN THE MENU"
    return ("!!! DETECTED !!!\n"
            ".................\n"
            f"{body}{tip}\n"
            ".................\n"
            "PRESS CONTINUE")

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step < STORIES[kind][variant].__len__() - 1:
            step += 1
            self.next_prompt_id = "RMU_REBEL_DETECTED"
            return
        step = 0
        if kind == "execution":
            # same flow as a confirmed death (the rebel cannot be revived)
            localdata.bivouac_region = -1
            localdata.current_region = -1
            self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
        else:
            self.next_prompt_id = functions.next_page_after_round(next_id)

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda: text()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("DETECTED"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
