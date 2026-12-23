from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import weapons
import functions

# set by RMU_JOB_OFFERINGS_MAIN before this page is shown
weapon_id = -1

# standard attachments of looted weapons, same as rule 8 in gamedata/unlockings_scoretable_base.py
# (the DMR/sniper hint of rule 8 is left out, it does not apply to handguns)
STANDARD_ATTACHMENTS = [
    "[MUZZLE]: STANDARD MUZZLE",
    "[RAILS]: RAIL COVER",
    "[SCOPES]: BUILT-IN IRONSIGHT / FOLDING IRONSIGHT",
    "[UNDERBARRELS]: UNDERBARREL RAIL",
    "[MAGAZINES]: STANDARD MAGAZINE",
]

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def weapon_name() -> str:
    if weapon_id < 0:
        return "HANDGUN"
    return weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_NAME].upper()

def attachments_text() -> str:
    return "".join(f"- {line}\n" for line in STANDARD_ATTACHMENTS)

#mandatory
msg = [
    lambda:
        "JOB ACCEPTED\n"
        "......\n"
        "Your contact meets you behind the old cannery and looks at your empty holster.\n"
        f"\"A job like this and no sidearm? Not on my watch. We stashed one for you on Auroa:\n"
        f"a [{weapon_name()}]. Pick it up, but keep it quiet.\"\n"
        "......\n"
        "YOU CANNOT AFFORD A HANDGUN YET, SO YOU GET A ONE-TIME PERMISSION:\n"
        f"BUY THE [{weapon_name()}] ONCE IN THE IN-GAME SHOP.\n"
        "YOU MAY KEEP IT AFTERWARDS.\n"
        "......\n"
        f"EQUIP THESE STANDARD ATTACHMENTS ON THE [{weapon_name()}]:\n"
        f"{attachments_text()}"
        "......\n"
        f"FINALLY, CLEAN THE [{weapon_name()}].\n"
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
