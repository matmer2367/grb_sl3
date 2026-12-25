from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Story of the awakening (once, at a very high CV): a civilian wakes up from the brainwashing.
step = 0

import random

# One variant per page is drawn per awakening, so every awakening tells a different story.
# No pronouns: the gender is not drawn yet.
AWAKENINGS = [
    "A SPIKE OF STATIC. THEN SILENCE.\n"
    "The mission feed dies in your head, just for a second. In that second you hear it:\n"
    "someone else, breathing in the dark. Not the operative. Someone who was buried alive.",

    "THE SIGNAL STUTTERS LIKE A DYING RADIO.\n"
    "Under the noise there is a voice, older and quieter than the soldier's. It is counting.\n"
    "Days. Years. It has been counting for a very long time.",

    "FOR A HEARTBEAT THE MISSION VANISHES.\n"
    "A church bell. A kitchen. A name shouted across a yard. None of it belongs to the soldier.\n"
    "Somewhere on this island, a stranger just opened their eyes.",
]

CIVILIAN_FOUND = [
    "A civilian stops dead in the middle of a road. One of the 'educated': Skell Tech's quiet ones.\n"
    "The conditioning cracks like ice under a boot. A street. A family. A door that used to be home.\n"
    "And then the memory of the white room, and who put them there.",

    "On a checkpoint line, a civilian drops the crate they were told to carry.\n"
    "The guard shouts. The civilian does not hear. They are somewhere else, somewhere real,\n"
    "and everything they ever lost comes back at once.",

    "Skell Tech called it order. The civilian wakes from it in a ditch behind the settlement,\n"
    "hands shaking. Hands that were taught to obey close slowly into fists.\n"
    "The haze is gone. The anger is not.",
]

BACKSTORIES = [
    "THE BAKER.\n"
    "Skell Tech declared the harvest 'property of the state', and the ovens went cold. A neighbour was\n"
    "dragged away for hiding flour. The baker watched, said nothing, and was 'educated' anyway.\n"
    "They came out of the white room speaking only when spoken to.",

    "THE MECHANIC.\n"
    "They kept the old pumps of the valley running. Skell Tech wanted the pumps silent and the water sold.\n"
    "One refusal was enough: a night, a van, a needle. The village did not look up when the mechanic\n"
    "walked home with an empty stare. Nobody did.",

    "THE TEACHER.\n"
    "The school became a checkpoint. The children went to the camps. The lessons became a loop of slogans\n"
    "from a speaker. They told the teacher to forget the names of the pupils.\n"
    "For a long time, it worked.",

    "THE FISHER.\n"
    "Drones sank the boats 'for safety'. Whoever protested was taken. When the fisher came back,\n"
    "the family had been moved on. The harbour was empty, and so was the head.",
]

OUTSIDER = [
    "There is no way back. The door is boarded, the name on it scratched out,\n"
    "and the neighbours cross the street. They fear what was done to the civilian,\n"
    "and fear even more being seen next to it. Only the fires in the hills still burn for the forgotten.",

    "The civilian walks the old streets like a ghost. Nobody greets. Nobody asks.\n"
    "To them, someone Skell Tech touched is a danger. So the civilian sees it all from the outside:\n"
    "empty shelves, thin children, a silence that has teeth.",

    "Not a soldier. Not a neighbour. Something that fell between both.\n"
    "But the haze is gone now, and the civilian sees what the others never got back:\n"
    "hungry settlements, locked doors, people who stopped speaking out loud.",
]

DEBT = [
    "Somebody left bread on a windowsill all those months and never asked why. That is the debt.\n"
    "No squad, no orders, no plan. Only a pistol and the memory of how the machine works from inside.\n"
    "Fights will be close, quiet and personal. Whoever is taken alive can tell where the others are kept.",

    "An old woman hid the civilian in a cellar for two winters. She never wanted thanks.\n"
    "The civilian owes her, and everyone like her. No squad, no orders, only inside knowledge.\n"
    "Close, quiet fights. Whoever is taken alive can tell where the others are kept.",

    "They are still out there: the ones who were taken the same night, and never came back.\n"
    "The civilian knows where Skell Tech keeps people like them. No squad, no orders, no plan.\n"
    "Only a name to find, and the rest of the island to get through.",
]

_choice = None

def _draw() -> None:
    global _choice
    _choice = [random.randrange(len(v)) for v in (AWAKENINGS, CIVILIAN_FOUND, BACKSTORIES, OUTSIDER, DEBT)]

_draw()

COLD_OPEN = (
    "[ BLACK SCREEN ]\n\n"
    "        ...\n"
    "        ...\n"
    "        a heartbeat.\n\n"
    "        Somewhere, a very long way down, someone is waking up."
)

def _pages() -> list:
    return [
        COLD_OPEN,
        "[ INT. THE SOLDIER'S HEAD - NIGHT ]\n\n" + AWAKENINGS[_choice[0]],
        "[ EXT. AUROA - THE SETTLEMENTS - DAWN ]\n\n" + CIVILIAN_FOUND[_choice[1]],
        "[ FLASHBACK - THE WHITE ROOM ]\n\n" + BACKSTORIES[_choice[2]],
        "[ EXT. THE OLD STREETS - DAY ]\n\n" + OUTSIDER[_choice[3]],
        "[ CLOSE ON THE CIVILIAN'S FACE ]\n\n" + DEBT[_choice[4]],

        "[ TITLE CARD ]\n\n"
        "TWO PEOPLE. ONE ISLAND. ONE ENEMY.\n\n"
        "YOU CAN NOW PLAY TWO CHARACTERS: THE SQUAD OPERATIVE AND THE REBEL CIVILIAN.\n"
        "You can switch between the squad operative and the rebel civilian at any time in the menu ([w]).\n"
        "Both stories go on in parallel. The operative stays frozen while the rebel is played.\n"
        "Nobody tells the civilian how far this goes. You can fight for the people, on your own terms.\n"
        "Skell Tech made them quiet. Now they are not.",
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
