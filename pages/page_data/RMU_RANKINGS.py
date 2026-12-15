from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
import localdata
from gamedata import teams

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def is_qualified(row_index: int) -> bool:
    req = teams.data[row_index + teams.C_REQUIRED_SCORETYPES_FOR_LAMBDA]
    if req is None:
        return True
    return bool(teams.data[row_index + teams.C_LAMBDA_CONDITION](*functions.get_score_values_types_rawstr(req)))

def recieve_rankings_str() -> str:
    text = ""
    for i in functions.data_iterate_index(teams.data, teams.R_LENGTH):
        team_id = i // teams.R_LENGTH
        name = teams.data[i + teams.C_NAME]
        req_text = teams.data[i + teams.C_REQ_TEXT]
        if team_id == localdata.current_team_id:
            state = "CURRENT"
        elif is_qualified(i):
            state = "AVAILABLE"
        else:
            state = "LOCKED"
        text += f"[{state}] {name}\n"
        if req_text:
            text += f"\t{req_text}\n"
    return text + "......\nSCORES: " + ", ".join(f"{k}:{v}" for k, v in zip(localdata.score[::2], localdata.score[1::2]))

#mandatory
msg = [
    lambda: recieve_rankings_str()
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage("RANKINGS"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
