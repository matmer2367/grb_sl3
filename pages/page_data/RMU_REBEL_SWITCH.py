from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import rebel_story
from ..bcolors import bcolors
from . import REGISTER_KILLS_PIVOT, REGISTER_HEADSHOTS_PIVOT, RMU_REGION_ASK, RMU_TELEPORT_NOTICE

def do_switch() -> str:
    localdata.switch_pending = False
    old_unlockings = list(localdata.unlockings)
    # the report right before the switch just asked for the in-game counters: they are the new person's baseline
    counters = (localdata.kills_current, localdata.headshots_current, localdata.cqc_current)
    new_person = functions.switch_character()
    localdata.kills_pivot = localdata.kills_current = counters[0]
    localdata.headshots_pivot = localdata.headshots_current = counters[1]
    localdata.cqc_pivot = localdata.cqc_current = counters[2]
    localdata.kills_pivot_is_set = localdata.headshots_pivot_is_set = localdata.cqc_pivot_is_set = True
    localdata.kills_surplus = localdata.headshots_surplus = localdata.cqc_surplus = 0
    if new_person:
        # a new person starts like after a death: the weapons are explained next
        localdata.weapons_instruction_pending = True
    RMU_TELEPORT_NOTICE.next_id = functions.pivots_done_next_page()
    functions.save_localdata_to_file()
    from . import RMU_WORLD_CHANGE_NOTICE
    return RMU_WORLD_CHANGE_NOTICE.route(old_unlockings, "RMU_TELEPORT_NOTICE") if new_person else "RMU_TELEPORT_NOTICE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "n":
            self.next_prompt_id = "RMU_MENUE"
        elif result.result == "y":
            # first one last STOCK MARKET (items do not move to the other character), then the region question
            self.next_prompt_id = "RMU_SWITCH_SELL"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def prepare_region_ask() -> None:
    RMU_REGION_ASK.title = "SWITCH CHARACTER"
    RMU_REGION_ASK.pr.color = bcolors.PURPLE
    RMU_REGION_ASK.on_done = do_switch
    RMU_REGION_ASK.cancellable = True

def to_rebel() -> bool:
    return not localdata.rebel_active

def target_gender():
    '''Gender of the person we switch to, or None if that person does not exist yet.'''
    stash = localdata.rebel_stash
    if stash and stash.get("unlocking_scoretable"):
        return functions.current_person_gender_text(stash["unlocking_scoretable"])
    return None

def role_text() -> str:
    gender = target_gender()
    if to_rebel():
        if gender is None:
            gender_text = (
                "- the rebel may be a man or a woman: the gender is drawn when the person is created.\n"
                "  You will be told which one: pick exactly that gender in the character creator\n"
                "  (every gender has its own faces and hair)\n"
            )
        else:
            gender_text = f"- gender in the character creator: {gender}\n"
        return (
            "ROLE: REBEL CIVILIAN\n"
            "- a new person with his own scores, rewards, weapons and identity (random look)\n"
            f"{gender_text}"
            "- close combat and grab enemies are allowed from the start (no BR penalty)\n"
            "- no Skell Tech raid, no squads: the civilian fights on his own\n"
            "- his story advances with what he does: outposts he clears with REPORT CLEARANCE (LB)\n"
            "  and headshots / close combat takedowns (MLK).\n"
            "  If he dies, the progress is lost.\n"
            "-----------------------------\n"
            f"{rebel_story.MOTIVE}"
        )
    return (
        "ROLE: OPERATOR\n"
        f"- gender in the character creator: {gender or 'MALE'}\n"
        "- the frozen operator continues exactly where he stopped (scores, squad, teammate, look)\n"
    )

#mandatory
msg = [
    lambda:
        "SWITCH CHARACTER\n"
        "-----------------------------\n"
        f"{role_text()}"
        "-----------------------------\n"
        "ALL COSMETICS AND SETTINGS CHANGE WITH THE PERSON.\n"
        "Adapt them as listed on the cosmetic and settings update pages BEFORE you play on.\n"
        "The other character is saved and stays frozen. Switch now?"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("y"), userInput.CharCondition("n")]}
