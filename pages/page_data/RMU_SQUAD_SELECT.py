from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import squads, teammates
from ..bcolors import bcolors
from pages.page_data import RMU_NEW_TEAMMATE_NOTIFY, RMU_LAST_SQUAD_WARNING, RMU_JOB_HDG_NOTICE

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        sid = result.result
        # the squad can only be chosen while no squad is joined (at the start and after a squad was wiped out)
        if localdata.current_squad_id != -1:
            return
        if sid in functions.get_joinable_squad_ids():
            functions.join_squad(sid)
            # the permanent partner has to be set up in the lobby: same instructions as for an outpost teammate
            RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id = squads.data[sid*squads.R_LENGTH+squads.C_TEAMMATE_ID]
            if set(localdata.squads_alive) <= {sid}:
                # the last squad alive: warn about the danger first
                RMU_LAST_SQUAD_WARNING.next_id = "RMU_NEW_TEAMMATE_NOTIFY_INFO"
                after = "RMU_LAST_SQUAD_WARNING"
            else:
                after = "RMU_NEW_TEAMMATE_NOTIFY_INFO"
            # the squad only allows certain handguns: if none can be afforded, the squad hands one out (every time)
            wid = functions.hdg_notice_needed()
            if wid != -1:
                RMU_JOB_HDG_NOTICE.weapon_id = wid
                RMU_JOB_HDG_NOTICE.next_id = after
                RMU_JOB_HDG_NOTICE.from_squad = True
                after = "RMU_JOB_HDG_NOTICE"
            self.next_prompt_id = after

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_squads_str() -> str:
    out = ""
    joinable = functions.get_joinable_squad_ids()
    visible = functions.visible_squad_ids()
    for sid in [x for x in localdata.squads_alive if x in visible]:
        i = sid*squads.R_LENGTH
        name = squads.data[i+squads.C_NAME].upper()
        met = sid in joinable
        partner = teammates.data[squads.data[i+squads.C_TEAMMATE_ID]*teammates.R_LENGTH+teammates.C_NAME].upper()
        marker = "(CURRENT) " if sid == localdata.current_squad_id else ""
        line = f"[{sid}] {marker}{name}\n    {squads.data[i+squads.C_LORE]}\n    PARTNER: {partner} (PERMANENT)\n    REQUIREMENTS: {squads.data[i+squads.C_REQ_TEXT]}"
        warn = functions.blueprint_warning_str(functions.missing_blueprints_for_squad(sid)) if sid < squads.BASE_ROWS else ""
        if warn:
            line += "\n" + warn.rstrip("\n")
        out += (line if met else f"{bcolors.RED}{line}{bcolors.ENDC}") + "\n"
    if out == "":
        out = "NO SQUADS LEFT\n"
    return out

def get_hint() -> str:
    if localdata.current_squad_id != -1:
        return "YOU ARE ALREADY IN A SQUAD. YOU CAN CHOOSE AGAIN AFTER IT WAS WIPED OUT."
    return f"{bcolors.RED}RED{bcolors.ENDC} = REQUIREMENTS NOT MET. CHOOSE A SQUAD:"

#mandatory
msg = [
    lambda:
        "SQUADS WILLING TO TAKE YOU IN\n"
        "-----------------------------\n"
        f"{get_squads_str()}"
        "-----------------------------\n"
        "NOTICE: If you die, your whole squad is wiped out by Skell Tech\n"
        "and can no longer be chosen. Without squads the game is over.\n"
        f"{get_hint()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_OPTION
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}
