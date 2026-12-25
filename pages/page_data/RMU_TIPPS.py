from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata
from utils import text_list
from gamedata import scoretypes, temporary_values, scoretypes_descriptions as sd

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "u":
            self.next_prompt_id = "RMU_TIPPS_UNLOCKS"
        if result.result == "j":
            self.next_prompt_id = "RMU_TIPPS_JOBS"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass


TIPPS = [
    "At low equipment and no job, try to collect plants and items and clear stationed or patrolling soldiers",
    "If good equipment and good job, circle trough the map and loot chests at outposts or clear them or make missions (story, sidequests, any kind)",
    "Press U to see which scores unlock keys, items, cosmetics and team perks.",
    "CQC kills give 10 MLK each. Headshots and CQC kills raise PK, so more of your BR gain becomes MLK.",
]

def score_name(code: str) -> str:
    d = scoretypes.data
    for i in range(d.__len__() // scoretypes.R_LENGTH):
        if d[i*scoretypes.R_LENGTH+scoretypes.C_CODE] == code:
            return d[i*scoretypes.R_LENGTH+scoretypes.C_NAME]
    # temporary values (e.g. PK) are no score types
    d = temporary_values.data
    for i in range(d.__len__() // temporary_values.R_LENGTH):
        if d[i*temporary_values.R_LENGTH+temporary_values.C_CODE] == code:
            return d[i*temporary_values.R_LENGTH+temporary_values.C_NAME]
    return code

def get_score_types_table() -> str:
    rows = []
    for i in range(sd.data.__len__() // sd.R_LENGTH):
        code = sd.data[i*sd.R_LENGTH+sd.C_CODE]
        rows.append([code, score_name(code), sd.data[i*sd.R_LENGTH+sd.C_EARNED_BY], sd.data[i*sd.R_LENGTH+sd.C_USED_FOR]])
    return text_list.format_table(["CODE", "NAME", "EARNED BY", "USED FOR"], rows, [4, 12, 32, 25], title="SCORE TYPES")

#mandatory
msg = [
    lambda: text_list.format_list("TIPPS", TIPPS, "NO TIPPS AVAILABLE", numbered=False) + "\n\n" + get_score_types_table()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.PromptKeyOption(22, "U", "UNLOCK CONDITIONS"),
            console_prompt.PromptKeyOption(23, "J", "JOBS")
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("u"), userInput.CharCondition("j")]}