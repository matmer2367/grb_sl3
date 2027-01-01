from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import weapons
import functions

# set by RMU_JOB_OFFERINGS_MAIN before this page is shown
weapon_id = -1
# where to continue and whether the notice comes from a squad (instead of a job); set by the caller
next_id = "RMU_MENUE"
from_squad = False

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = next_id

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
    return "".join(f"- {line}\n" for line in functions.get_weapon_attachment_lines(weapon_id))

#mandatory
msg = [
    lambda:
        f"{'SQUAD JOINED' if from_squad else 'JOB ACCEPTED'}\n"
        "......\n"
        f"{'Your new squad leader' if from_squad else 'Your contact'} meets you behind the old cannery and looks at your empty holster.\n"
        f"\"{'Squad work' if from_squad else 'A job like this'} and no sidearm? Not on my watch. We stashed one for you on Auroa:\n"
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
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
