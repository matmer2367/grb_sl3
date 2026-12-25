from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

# Story pages of the Skell Tech raid. Pages 3 and 4 (underground squads) only come with a high MLK / AS
# and at least one squad whose requirement is met. Otherwise the player plays on as before (same identity).
step = 0
CONTACT_STEP = 2   # first page of the squad contact (no raid story again)

STORY = [
    "The Skell Tech Company found out about the activities of the team and is combing through the area.\n"
    "In doing so they found the secret hideout and learned of the group I worked for.\n"
    "The rebellion of the population could not withstand them and very many were arrested.\n"
    "Now I manage to get out of these areas and I am holed up in a safe settlement.",

    "It makes no sense for me to keep fighting: the stakes are set far too strong for the Skell militants.\n"
    "Im forced to go underground among the oppressed population for a while, as a civilian.",

    "While I keep my head down, I find out that there are also groups of people who have long been working\n"
    "in secret against these organisations and who know about the machinations of malice.",

    "These organisations have already heard many rumours about me\n"
    "and would be interested in taking them in.",
]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result != "c":
            return
        last = STORY.__len__() - 1
        if step == 1 and not functions.squad_phase_is_reachable():
            # not enough standing for the squads: the game goes on as before (a new identity only comes with death)
            step = 0
            functions.dissolve_team_after_raid()
            self.next_prompt_id = "RMU_SKELL_RAID_SKIN"
        elif step == last:
            step = 0
            functions.start_squad_phase()
            self.next_prompt_id = "RMU_SQUAD_SELECT"
        else:
            step += 1
            self.next_prompt_id = "RMU_SKELL_RAID"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        f"{'!!! SKELL TECH RAID !!!' if step < CONTACT_STEP else '!!! CONTACT !!!'}\n"
        "......\n"
        f"{STORY[step]}\n"
        "......\n"
        f"({step+1}/{STORY.__len__()})"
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
