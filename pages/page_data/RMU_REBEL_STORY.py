from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Story of the awakening (once, at a very high CV): a civilian wakes up from the brainwashing.
step = 0

import random

# page 2: how the civilian fell out of civilization (one variant is drawn per awakening; no pronouns: the gender is not drawn yet)
BACKSTORIES = [
    "The civilian was a baker in a village at the edge of the island. When Skell Tech declared the harvest\n"
    "'property of the state', the ovens went cold. A neighbour was dragged away for hiding flour.\n"
    "The civilian was 'educated' in a white room, and came out speaking only when spoken to.",

    "The civilian was a mechanic who kept the old pumps of the valley running. Skell Tech wanted\n"
    "the pumps silent and the water sold. One refusal was enough: a night, a van, a needle.\n"
    "The village did not look up when the civilian walked home with an empty stare. Nobody did.",

    "The civilian was a teacher. The school became a checkpoint, the children went to the camps,\n"
    "and the lessons were replaced by a loop of slogans from a speaker. The civilian was told\n"
    "to forget the names of the pupils. For a long time, it worked.",

    "The civilian was a fisher on the north coast. Skell Tech drones sank the boats 'for safety',\n"
    "and whoever protested was taken for conditioning. When the civilian came back, the family\n"
    "had been moved on. The harbour was empty, and so was the head.",
]
# pages 1, 2, 4 and 5 have variants as well (drawn together with the backstory once per awakening)
AWAKENINGS = [
    "My name, my face, the missions: for a moment nothing of it feels like mine.\n"
    "Somewhere in the noise of the island a voice stirs. It does not belong to the operative everybody knows.",

    "The signal in my head stutters, like a radio between two stations. Under the static there is\n"
    "another voice, older and quieter. It is not the operative's. It has been waiting a long time.",

    "For a heartbeat the mission fades and I hear something else: a church bell, a kitchen, a name\n"
    "called across a yard. None of it belongs to the soldier. Somebody else is breathing in the dark.",
]

CIVILIAN_FOUND = [
    "Not far from the soldier there is a civilian, one of many whom Skell Tech's conditioning once broke.\n"
    "A street, a family, a life before the drones: the memories come back. And the memory of being used.",

    "Out in the settlements one of the 'educated' stops mid-step. Years of obedience crack like ice.\n"
    "The civilian remembers a face, a voice, a door that used to be home. And remembers who took it.",

    "Between the checkpoints a civilian wakes from the long sleep Skell Tech called order.\n"
    "Hands that were taught to carry crates close slowly into fists. The haze is gone.",
]

OUTSIDER = [
    "The civilian is not part of any village any more. Not a soldier, not a neighbour: someone who fell\n"
    "between both. Then the haze lifts, and the civilian sees what the others never got back:\n"
    "hungry settlements, empty shelves, people who stopped speaking out loud.",

    "Home is gone. The door is boarded, the name on it scratched out, and the neighbours cross the street.\n"
    "They are afraid of what was done to the civilian, and more afraid of being seen near it.\n"
    "But outside the villages, in the hills, there are fires: people who hide, and who are hungry.",

    "The civilian walks back into the old streets as a ghost. Nobody greets, nobody asks.\n"
    "A civilian that Skell Tech touched is a danger to everybody. So the civilian sees it all\n"
    "from the outside: the empty shelves, the thin children, the silence.",
]

DEBT = [
    "No squad, no orders, no plan. Only a debt to the ones who kept the civilian hidden in the dark years,\n"
    "and the knowledge of how the machine works from the inside.\n"
    "The civilian will fight differently: close, personal and without the rules of the operative.\n"
    "Who is taken alive can tell where the others are kept.",

    "Somebody left bread on a windowsill all those months, and never asked why. That is the debt.\n"
    "No orders, no plan, only a pistol and the memory of how Skell Tech works.\n"
    "The civilian will fight close and personal, and prisoners will talk: they know where the others are kept.",

    "An old woman hid the civilian in a cellar through two winters. She never wanted thanks.\n"
    "The civilian owes her, and everyone like her. No squad, no orders, just the inside knowledge\n"
    "of the machine. Close, quiet fights. Who is taken alive can tell where the others are kept.",
]

_choice = None

def _draw() -> None:
    global _choice
    _choice = [random.randrange(len(v)) for v in (AWAKENINGS, CIVILIAN_FOUND, BACKSTORIES, OUTSIDER, DEBT)]

_draw()

def _pages() -> list:
    return [
        AWAKENINGS[_choice[0]],
        CIVILIAN_FOUND[_choice[1]],
        BACKSTORIES[_choice[2]],
        OUTSIDER[_choice[3]],
        DEBT[_choice[4]],

        "YOU CAN NOW PLAY TWO CHARACTERS: THE SQUAD OPERATIVE AND THE REBEL CIVILIAN.\n"
        "You can switch between the squad operative and the rebel civilian at any time in the menu ([w]).\n"
        "Both stories go on in parallel. The operative stays frozen while the rebel is played.\n"
        "Nobody tells the civilian how far this goes. You can fight for the people, on your own terms.",
    ]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        if step >= _pages().__len__() - 1:
            step = 0
            _draw()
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
        f"{_pages()[step]}\n"
        "......\n"
        f"({step+1}/{_pages().__len__()})"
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
