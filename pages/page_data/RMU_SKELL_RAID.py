from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions

# Story pages of the Skell Tech raid. Pages 3 and 4 (underground squads) only come with a high MLK / AS
# and at least one squad whose requirement is met. Otherwise the player plays on as before (same identity).
step = 0
CONTACT_STEP = 2   # first page of the squad contact (no raid story again)
PEACEFUL_STEP = 4  # contact of a quiet player who was never raided

STORY = [
    "The Skell Tech Company found out about the activities of the team and is combing through the area.\n"
    "In doing so they found the secret hideout and learned of the group I worked for.\n"
    "The rebellion of the population could not withstand them and very many were arrested.\n"
    "Skell suspected spies everywhere, so even the firms that seemed to be on its side were searched and dissolved.\n"
    "Now I manage to get out of these areas and I am holed up in a safe settlement.",

    "It makes no sense for me to keep fighting: the stakes are set far too strong for the Skell militants.\n"
    "Im forced to go underground among the oppressed population for a while, as a civilian.",

    "While I keep my head down, I find out that there are also groups of people who have long been working\n"
    "in secret against these organisations and who know about the machinations of malice.",

    "These organisations have already heard many rumours about me\n"
    "and would be interested in taking them in.",

    # contact without raid (quiet player, BR low)
    "I killed my targets like a professional: precise, controlled, never brutal and never at random.\n"
    "Whether I struck in silence or with a loud but perfectly placed shot, nothing was wasted and nobody else got hurt.\n"
    "Maybe that is exactly why Skell never found me. But the people who fight in the shadows noticed how I worked: cleanly, efficiently, without a trace.",

    "These organisations had watched me for a long time\n"
    "and were interested in taking me in. They had seen how precisely and soberly I worked.",

    # lore: why the old firms and shares are gone after joining
    "But they do not take anyone who still has ties to the open world.\n"
    "Everything I earned, I earned by selling to the firms on the market. Every deal is on record, and so is every share I may hold.\n"
    "I drop these ties and leave everything I own in the open behind. Nobody is allowed to find a trail to the squads.",

    "Skell Tech knows me as an enemy. When I vanish without a trace, it wants to know who hid me.\n"
    "It cannot find out, so it treats every firm on the market as a suspect, whether I ever dealt with it or not.\n"
    "The firms that work against Skell fare worst: my disappearance is the perfect excuse to get rid of them.\n"
    "Skell Tech and Sentinel break them all up and share the spoils. The market belongs only to the two of them now.\n"
    "There is no way back. From now on I only exist among the squads.",
]

BACK_KEY = console_prompt.PromptKeyOption(31, "B", "BACK TO MENU")

def is_voluntary() -> bool:
    '''The quiet player chose to join via the menu (no raid): he may still back out before the last page.'''
    return step >= PEACEFUL_STEP and not functions.localdata.teams_destroyed

def update_back_key() -> str:
    if "pr" in globals():
        visible = any(k.key == "B" for k in pr.key_options)
        if is_voluntary() and not visible:
            pr.key_options.append(BACK_KEY)
        elif not is_voluntary() and visible:
            pr.key_options[:] = [k for k in pr.key_options if k.key != "B"]
    return ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global step
        if result.result == "b" and is_voluntary():
            step = 0
            self.next_prompt_id = "RMU_MENUE"
            return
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
        f"{update_back_key()}"
        f"{'!!! SKELL TECH RAID !!!' if step < CONTACT_STEP else '!!! CONTACT !!!'}\n"
        "......\n"
        f"{STORY[step]}\n"
        "......\n"
        f"({step+1 if step < PEACEFUL_STEP else step-PEACEFUL_STEP+1}/{PEACEFUL_STEP if step < PEACEFUL_STEP else STORY.__len__()-PEACEFUL_STEP})"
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
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c"), userInput.CharCondition("b")]}
