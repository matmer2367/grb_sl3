from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from ..bcolors import bcolors
import localdata
from pages.page_data import RMU_JOB_CONFIRM
from gamedata import teams, squads, buyers

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "h":
            self.next_prompt_id = "RMU_JOB_OFFERINGS_REQUIREMENTS_VIEW"
        if result.result == "l":
            # delays the Skell Tech raid (keeps the teams hidden longer)
            functions.buy_raid_cover(squads.LAY_LOW_PRICE, squads.LAY_LOW_REPORTS)
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"
        if result.result == "m":
            # only the job offerings notification is marked as read
            localdata.job_offerings_notification = False
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"
        if result.result == "r":
            localdata.current_team_id = teams.NO_TEAM
            localdata.job_offerings_notification = False
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if localdata.job_offerings.__len__() > 0 and localdata.job_offerings.__len__() // localdata.JOB_OFFERINGS_R_LENGTH > result.result:
            RMU_JOB_CONFIRM.team_id = localdata.job_offerings[result.result*localdata.JOB_OFFERINGS_R_LENGTH+localdata.JOB_OFFERINGS_C_ID]
            self.next_prompt_id = "RMU_JOB_CONFIRM"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def str_spy_hint(firm: int) -> str:
    if str(firm) not in localdata.firms_taken:
        return ""
    return (f"!! SKELL BOUGHT THIS FIRM: SPY JOB. YOU GATHER INTEL ({functions.SPY_INTEL_TYPE.get(firm, 'MLK')} "
            f"+{functions.SPY_INTEL_PER_REPORT}/REPORT) INSTEAD OF DELIVERING GOODS.")

def recieve_current_job_offerings_options():
    str = ""
    for i in functions.data_iterate_index(localdata.job_offerings, localdata.JOB_OFFERINGS_R_LENGTH):
        name = localdata.job_offerings[i+localdata.JOB_OFFERINGS_C_NAME]
        tid = localdata.job_offerings[i+localdata.JOB_OFFERINGS_C_ID]
        str += f"[{i//localdata.JOB_OFFERINGS_R_LENGTH}] {name}\n"
        firm = buyers.job_firm_of(tid)
        if firm >= 0:
            str += f"    RECRUITING FIRM: {buyers.name(firm).upper()}\n"
            if str_spy_hint(firm):
                str += f"    {str_spy_hint(firm)}\n"
        str += functions.blueprint_warning_str(functions.missing_blueprints_for_team(tid))
    return str

def get_lay_low_text() -> str:
    if not functions.raid_can_be_delayed():
        return ""
    text = f"[l]: LAY LOW ({squads.LAY_LOW_PRICE}): Skell Tech is less likely to find the teams for {squads.LAY_LOW_REPORTS} reports\n"
    if localdata.cover_reports > 0:
        text += f"    (you are covered for {localdata.cover_reports} more report(s))\n"
    return text

def get_offerings_text() -> str:
    if localdata.job_offerings.__len__() == 0:
        return "NO JOBS ARE BEING OFFERED RIGHT NOW\n"
    return recieve_current_job_offerings_options()

#mandatory
msg = [
    lambda:
        f"{get_offerings_text()}\n"
        "[h]: SEE JOB REQUIREMENTS LIST\n"
        f"{get_lay_low_text()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT_JOB,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_OPTION,
            console_prompt.templates.PromptKeyOptionsTemplate.MARK_AS_READ
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999), userInput.CharCondition("h"), userInput.CharCondition("m"), userInput.CharCondition("l")]}