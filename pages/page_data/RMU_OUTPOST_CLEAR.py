from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import RMU_NEW_TEAMMATE_NOTIFY
from ..bcolors import bcolors
import localdata, functions
from gamedata import base_types

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        d = base_types.data
        drlen = base_types.R_LENGTH
        dsize = d.__len__() // drlen

        value = d[result.result*drlen+base_types.C_SCORE_VALUE] if result.result*drlen+base_types.C_SCORE_VALUE < d.__len__() else 0
        functions.add_score_surplus("LB", value, "OUTPOST CLEARED")
        if localdata.rebel_active:
            localdata.report_clearances += 1
        lb_now = (functions.get_score_value("LB") or 0) + functions.get_score_surplus_value("LB")

        # no new teammates while the teams are wiped out
        if not localdata.teams_destroyed and lb_now >= 700 and functions.get_new_teammate_random_weapon_id() != -1 and localdata.current_teammates.__len__() < 1 and functions.pick_teammate_id() != -1:
            RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id = functions.pick_teammate_id()
            self.next_prompt_id = "RMU_NEW_TEAMMATE_NOTIFY"
        else:
            self.next_prompt_id = "RMU_MENUE"
        # show a confirmation first, then continue to the page chosen above
        from pages.page_data import RMU_OUTPOST_CLEAR_RESULT
        idx = result.result * drlen + base_types.C_NAME
        RMU_OUTPOST_CLEAR_RESULT.cleared = (d[idx] if idx < d.__len__() else "", value, self.next_prompt_id)
        self.next_prompt_id = "RMU_OUTPOST_CLEAR_RESULT"
        functions.save_localdata_to_file()
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_outposts_table():
    str = ""
    d = base_types.data
    drlen = base_types.R_LENGTH
    dsize = d.__len__() // drlen

    for i in range(dsize):
        name = d[i*drlen+base_types.C_NAME]
        str += f"[{i}] {name.upper()}\n"
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_outposts_table()}"
        "......\n"
        f"PRESS [NUMBER] TO SELECT OUTPOST"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}