from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Story of the awakening (once, at a very high CV): a civilian wakes up from the brainwashing.
step = 0

import random

# One variant per page is drawn per awakening, so every awakening tells a different story.
# No pronouns: the gender is not drawn yet.
AWAKENINGS = [
    "A SPIKE OF STATIC. THEN SILENCE.\n"
    "The mission feed dies in your head, just for a second. In\n"
    "that second you hear it: someone else, breathing in the\n"
    "dark. Not the operator. Someone who was buried alive.",

    "THE SIGNAL STUTTERS LIKE A DYING RADIO.\n"
    "Under the noise there is a voice, older and quieter than the\n"
    "operator's. It is counting. Days. Years. It has been\n"
    "counting for a very long time.",

    "FOR A HEARTBEAT THE MISSION VANISHES.\n"
    "A church bell. A kitchen. A name shouted across a yard. None\n"
    "of it belongs to the operator. Somewhere on this island, a\n"
    "stranger just opened their eyes.",
]

CIVILIAN_FOUND = [
    "A civilian stops dead in the middle of a road. One of the\n"
    "'educated': Skell Tech's quiet ones. The conditioning cracks\n"
    "like ice under a boot. A street. A family. A door that used\n"
    "to be home. And then the memory of the white room, and who\n"
    "put them there.",

    "On a checkpoint line, a civilian drops the crate they were\n"
    "told to carry. The guard shouts. The civilian does not hear.\n"
    "They are somewhere else, somewhere real, and everything they\n"
    "ever lost comes back at once.",

    "Skell Tech called it order. The civilian wakes from it in a\n"
    "ditch behind the settlement, hands shaking. Hands that were\n"
    "taught to obey close slowly into fists. The haze is gone.\n"
    "The anger is not.",
]

BACKSTORIES = [
    "THE BAKER.\n"
    "Skell Tech declared the harvest 'property of the state', and\n"
    "the ovens went cold. A neighbour was dragged away for hiding\n"
    "flour. The baker watched, said nothing, and was 'educated'\n"
    "anyway. They came out of the white room speaking only when\n"
    "spoken to.",

    "THE MECHANIC.\n"
    "They kept the old pumps of the valley running. Skell Tech\n"
    "wanted the pumps silent and the water sold. One refusal was\n"
    "enough: a night, a van, a needle. The village did not look\n"
    "up when the mechanic walked home with an empty stare. Nobody\n"
    "did.",

    "THE TEACHER.\n"
    "The school became a checkpoint. The children went to the\n"
    "camps. The lessons became a loop of slogans from a speaker.\n"
    "They told the teacher to forget the names of the pupils. For\n"
    "a long time, it worked.",

    "THE FISHER.\n"
    "Drones sank the boats 'for safety'. Whoever protested was\n"
    "taken. When the fisher came back, the family had been moved\n"
    "on. The harbour was empty, and so was the head.",
]

OUTSIDER = [
    "There is no way back. The door is boarded, the name on it\n"
    "scratched out, and the neighbours cross the street. They\n"
    "fear what was done to the civilian, and fear even more being\n"
    "seen next to it. Only the fires in the hills still burn for\n"
    "the forgotten.",

    "The civilian walks the old streets like a ghost. Nobody\n"
    "greets. Nobody asks. To them, someone Skell Tech touched is\n"
    "a danger. So the civilian sees it all from the outside:\n"
    "empty shelves, thin children, a silence that has teeth.",

    "Not a soldier. Not a neighbour. Something that fell between\n"
    "both. But the haze is gone now, and the civilian sees what\n"
    "the others never got back: hungry settlements, locked doors,\n"
    "people who stopped speaking out loud.",
]

DEBT = [
    "Somebody left bread on a windowsill all those months and\n"
    "never asked why. That is the debt. No squad, no orders, no\n"
    "plan. Only a pistol and the memory of how the machine works\n"
    "from inside. Fights will be close, quiet and personal.\n"
    "Whoever is taken alive can tell where the others are kept.",

    "An old woman hid the civilian in a cellar for two winters.\n"
    "She never wanted thanks. The civilian owes her, and everyone\n"
    "like her. No squad, no orders, only inside knowledge. Close,\n"
    "quiet fights. Whoever is taken alive can tell where the\n"
    "others are kept.",

    "They are still out there: the ones who were taken the same\n"
    "night, and never came back. The civilian knows where Skell\n"
    "Tech keeps people like them. No squad, no orders, no plan.\n"
    "Only a name to find, and the rest of the island to get\n"
    "through.",
]

_choice = None

def _draw() -> None:
    global _choice
    _choice = [random.randrange(len(v)) for v in (AWAKENINGS, CIVILIAN_FOUND, BACKSTORIES, OUTSIDER, DEBT)]

_draw()

COLD_OPEN = (
    "...\n"
    "...\n"
    "a heartbeat.\n\n"
    "Somewhere, a very long way down, someone is waking up."
)

def _pages() -> list:
    return [
        COLD_OPEN,
        AWAKENINGS[_choice[0]],
        CIVILIAN_FOUND[_choice[1]],
        BACKSTORIES[_choice[2]],
        OUTSIDER[_choice[3]],
        DEBT[_choice[4]],

        "ONE ISLAND. ONE ENEMY. ANOTHER PERSON FIGHTING IT.\n\n"
        "YOU CAN NOW ALSO PLAY THE REBEL CIVILIAN.\n\n"
        "Switch between the rebel and your other character at any\n"
        "time in the menu ([w]).\n"
        "The stories go on in parallel.\n"
        "Your other character stays frozen while the rebel is played.\n\n"
        "Nobody tells the civilian how far this goes.\n"
        "You can fight for the people, on your own terms.\n"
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
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
