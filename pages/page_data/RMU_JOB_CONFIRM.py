from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
import localdata
from pages.page_data import RMU_JOB_HDG_NOTICE
from gamedata import teams, buyers

# set by RMU_JOB_OFFERINGS_MAIN before this page is shown
team_id = teams.NO_TEAM

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            localdata.current_team_id = team_id
            localdata.job_offerings_notification = False
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()
            wid = functions.hdg_notice_needed()
            if wid != -1:
                RMU_JOB_HDG_NOTICE.weapon_id = wid
                RMU_JOB_HDG_NOTICE.next_id = "RMU_MENUE"
                RMU_JOB_HDG_NOTICE.from_squad = False
                self.next_prompt_id = "RMU_JOB_HDG_NOTICE"
            else:
                self.next_prompt_id = "RMU_MENUE"
        if result.result == "n":
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def job_name() -> str:
    return teams.data[team_id*teams.R_LENGTH+teams.C_NAME].upper()

def consequences() -> str:
    out = ""
    firm = buyers.job_firm_of(team_id)
    if firm >= 0 and str(firm) in localdata.firms_taken:
        out += (f"- SKELL BOUGHT {buyers.name(firm).upper()}: THIS IS A SPY JOB. YOU DELIVER NO GOODS TO THE FIRM,\n"
                f"  YOU GATHER INTEL ({functions.SPY_INTEL_TYPE.get(firm, 'MLK')} +{functions.SPY_INTEL_PER_REPORT} PER REPORT) AGAINST SKELL.\n")
    elif firm >= 0:
        out += (f"- YOU WORK FOR {buyers.name(firm).upper()}. WHAT THIS FIRM NEEDS, YOU CAN ONLY SELL TO THIS FIRM\n"
                f"  (UNLESS YOU OWN MORE THAN {buyers.MANAGER_SHARE}% OF ITS SHARES).\n")
    if localdata.current_team_id != teams.NO_TEAM:
        out += "- YOUR CURRENT JOB ENDS AND IS REPLACED BY THIS ONE.\n"
    out += (f"- THE JOB HAS REQUIREMENTS ({teams.data[team_id*teams.R_LENGTH+teams.C_REQ_TEXT]}).\n"
            "  IF YOU DO NOT MEET THEM ANYMORE LATER, YOU LOSE THE JOB AUTOMATICALLY.\n")
    out += "- YOU CAN QUIT THE JOB LATER ([r] IN THE JOB MENU).\n"
    miss = functions.blueprint_warning_str(functions.missing_blueprints_for_team(team_id), "  ")
    if miss:
        out += "- BEFORE YOU START:\n" + miss
    return out

#mandatory
msg = [
    lambda:
        f"!!! ACCEPT JOB: {job_name()} !!!\n"
        ".................\n"
        "THIS HAS CONSEQUENCES:\n"
        f"{consequences()}"
        ".................\n"
        "ACCEPT THE JOB?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("ACCEPT THE JOB?"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
