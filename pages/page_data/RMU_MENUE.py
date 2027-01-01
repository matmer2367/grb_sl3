from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from pages.page_data import RMU_NEW_TEAMMATE_NOTIFY
from gamedata import teams, teammates, unlocking_types

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            functions.save_localdata_to_file()
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
        if result.result == "w" and localdata.rebel_unlocked:
            self.next_prompt_id = "RMU_REBEL_SWITCH"
        if result.result == DEV_COMMAND:
            global dev_notice
            localdata.dev_mode = not localdata.dev_mode
            functions.save_localdata_to_file()
            dev_notice = f"DEVELOPER MODE {'ENABLED' if localdata.dev_mode else 'DISABLED'}\n"
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "m":
            # marks every remaining notification as read
            functions.acknowledge_all_unlockings()
            localdata.job_offerings_notification = False
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result >= len(VISIBLE_ENTRIES):
            self.next_prompt_id = "RMU_MENUE"
            return
        result.result = VISIBLE_ENTRIES[result.result]   # displayed number -> fixed entry id (hidden entries shift the numbers)
        if result.result == 0:
            self.next_prompt_id = "RMU_PERMITTED_BUY"
        if result.result == 1:
            self.next_prompt_id = "RMU_MARKET"
        if result.result == 2:
            self.next_prompt_id = "RMU_CONFISCATION_OVERVIEW"
        if result.result == 3:
            self.next_prompt_id = "RMU_WEAPON_INVENTORY_MAIN"
        if result.result == 4:
            self.next_prompt_id = "RMU_COSMETIC_EQUIPMENT_MAIN"
        if result.result == 5:
            self.next_prompt_id = "RMU_SEE_SETTINGS_MAIN"
        if result.result == 6:
            self.next_prompt_id = "RMU_OUTPOST_CLEAR"
        if result.result == 7:
            self.next_prompt_id = "RMU_OUTPOST_OVERVIEW"
        if result.result == 8:
            if localdata.squad_phase:
                self.next_prompt_id = "RMU_SQUAD_SELECT"
            else:
                self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"
        if result.result == 9:
            if localdata.current_teammates:
                RMU_NEW_TEAMMATE_NOTIFY.next_teammate_id = localdata.current_teammates[0]
                self.next_prompt_id = "RMU_NEW_TEAMMATE_NOTIFY_INFO"
            else:
                self.next_prompt_id = "RMU_MENUE"
        if result.result == 10:
            self.next_prompt_id = "RMU_SEE_RULES"
        if result.result == 11:
            self.next_prompt_id = "RMU_OPERATOR_DIED_CONFIRM"
        if result.result == 12:
            self.next_prompt_id = "RMU_STATISTICS"
        if result.result == 13:
            self.next_prompt_id = "RMU_TIPPS"
        if result.result == 14:
            self.next_prompt_id = "RMU_RESET_SAVE"
        if result.result == 15:
            functions.save_localdata_to_file()
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
        if result.result == 16:
            from pages.page_data import RMU_LOADOUT
            self.next_prompt_id = RMU_LOADOUT.start("RMU_MENUE")
        if result.result == 17:
            self.next_prompt_id = "RMU_OWNED"
        if result.result == 18:
            self.next_prompt_id = "RMU_OWN_FIRMS"
        if result.result == 19:
            self.next_prompt_id = "RMU_REBEL_LAY_LOW"
        if result.result == 20:
            from pages.page_data import RMU_SKELL_RAID
            RMU_SKELL_RAID.step = RMU_SKELL_RAID.PEACEFUL_STEP
            self.next_prompt_id = "RMU_SKELL_RAID"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def get_current_team_name() -> str:
    if localdata.squad_phase:
        if localdata.current_squad_id == -1:
            return "NO SQUAD (CHOOSE ONE IN [JOBS OFFERINGS])"
        return functions.squad_name(localdata.current_squad_id).upper()
    if localdata.teams_destroyed and localdata.current_team_id == teams.NO_TEAM and functions.raid_is_fresh():
        return "NO TEAM (WIPED OUT BY SKELL TECH)"
    return teams.data[localdata.current_team_id*teams.R_LENGTH+teams.C_NAME].upper()

def get_current_teammate_line() -> str:
    if not localdata.current_teammates:
        if localdata.squad_phase:
            return ""  # silent: without a squad there is no partner, nothing to report
        return "TEAMMATE: NONE\n"
    names = ", ".join(teammates.data[i*teammates.R_LENGTH+teammates.C_NAME].upper() for i in localdata.current_teammates)
    kind = "PERMANENT, STAYS WITH THE SQUAD" if localdata.squad_phase else "UNTIL YOUR NEXT REPORT"
    return f"TEAMMATE: [{names}] ({kind})\n"

def recieve_current_score_table():
    str = ""
    dscore = localdata.score
    drlen = localdata.SCORE_R_LENGTH
    dsize = dscore.__len__() // drlen

    for i in range(dsize):
        name = dscore[i*drlen+localdata.SCORE_C_TYPE_CODE]
        value = dscore[i*drlen+localdata.SCORE_C_NUM_VALUE]
        str += f"{name}:".ljust(6,".")+f"{value}\n"
    return str

def get_updates():
    str = ""
    if functions.get_changed_unlockings_type_filters(unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PERMA, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK).__len__() > 0:
        str += "- You have pending cosmetic changes to adapt\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.SETTING).__len__() > 0:
        str += "- You have pending changes to make for settings\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.ITEM_BUY_PERMISSION).__len__() > 0:
        str += "- You can buy new items now\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.RULE_IN_TEXT).__len__() > 0:
        str += "- There are new changes in rules\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.VEHICLE_TO_SPAWN).__len__() > 0:
        str += "- You can buy spawn new vehicles now\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.CLASS_TO_USE).__len__() > 0:
        str += "- You have to use a new class now\n"
    if localdata.job_offerings_notification and not localdata.rebel_active:
        str += "- You have new job offerings\n"
    if functions.squad_contact_due():
        str += "- Rumours about you are spreading among the secret organisations. After your next report someone will contact you\n"
    if functions.squad_offer_available():
        str += "- The secret organisations have noticed you. A new entry [JOIN THE SQUADS] is available (it dissolves all your firms and shares)\n"
    
    return str

ALL_LABELS = ["[BUY]", "[STOCK MARKET]", "[CONFISCATION]", "[ARMORY INVENTORY]", "[COSMETIC & EQUIPMENT]", "[SEE SETTINGS]", "[REPORT CLEARANCE]", "[OUTPOSTS]", "[JOBS OFFERINGS]", "[TEAMMATE: NONE]", "[SEE RULES]", "[MY OPERATOR DIED]", "[STATISTICS]", "[TIPPS]", "[RESET SAVE DATA]", "[EXIT GAME]", "[REGISTER WEAPONS IN USE]", "[OWNED ITEMS]", "[MY FIRMS]", "[LAY LOW]", "[JOIN THE SQUADS]"]
MENU_ORDER = [0, 1, 18, 2, 3, 4, 16, 17, 5, 6, 7, 19, 8, 20, 9, 10, 11, 12, 14, 15]   # entry ids in display order (16 sits below the cosmetics); 13 (TIPPS) now lives under SEE RULES
VISIBLE_ENTRIES = list(MENU_ORDER)   # fixed ids of the entries that are shown now (menu number -> entry id)
JOBS_OPTION_INDEX = 8
TEAMMATE_OPTION_INDEX = 9

def update_jobs_option_label() -> str:
    '''Called on every display of the menu (via the message lambda): the label follows the game state.'''
    if localdata.squad_phase:
        label = "[SQUADS]"
    else:
        label = "[JOBS OFFERINGS]"
    if "pr" in globals():  # message() is also called once while pr is being built
        labels = list(ALL_LABELS)
        labels[JOBS_OPTION_INDEX] = label
        if localdata.current_teammates:
            name = teammates.data[localdata.current_teammates[0]*teammates.R_LENGTH+teammates.C_NAME].upper()
            labels[TEAMMATE_OPTION_INDEX] = f"[TEAMMATE: {name}]"
        hidden = set()
        if not localdata.current_teammates:
            hidden.add(TEAMMATE_OPTION_INDEX)   # nobody to look at
        if not localdata.rebel_active:
            hidden.add(19)                      # only a hunted rebel lays low
        if not functions.squad_offer_available():
            hidden.add(20)                      # only offered to quiet players who the squads would take in
        if localdata.rebel_active:
            hidden.add(JOBS_OPTION_INDEX)       # a civilian has no jobs
        VISIBLE_ENTRIES[:] = [i for i in MENU_ORDER if i not in hidden]
        pr.options[:] = [console_prompt.PromptNumeratedOption(labels[i]) for i in VISIBLE_ENTRIES]
        switch_key_visible = any(k.key == "W" for k in pr.key_options)
        if localdata.rebel_unlocked and not switch_key_visible:
            pr.key_options.append(SWITCH_KEY)
        elif not localdata.rebel_unlocked and switch_key_visible:
            pr.key_options[:] = [k for k in pr.key_options if k.key != "W"]
    return ""

def get_character_line() -> str:
    if not localdata.rebel_unlocked:
        return ""
    line = f"CHARACTER: {'REBEL (CIVILIAN)' if localdata.rebel_active else 'OPERATOR'}  ([w] to switch)\n"
    hint = functions.rebel_progress_hint()
    if hint:
        line += f"REPUTATION: {hint.upper()}\n"
    warn = functions.rebel_heat_hint()
    if warn:
        line += f"!!! {warn} !!!\n"
    return line

SWITCH_KEY = console_prompt.PromptKeyOption(30, "W", "SWITCH CHARACTER")
DEV_COMMAND = "iddqd"   # secret: toggles the persistent developer mode
dev_notice = ""

def take_dev_notice() -> str:
    global dev_notice
    text, dev_notice = dev_notice, ""
    return text

#mandatory
msg = [
    lambda:
        f"{update_jobs_option_label()}"
        f"{recieve_current_score_table()}"
        "......\n"
        f"{get_character_line()}"
        f"CURRENT {'SQUAD' if localdata.squad_phase else 'TEAM'}: [{get_current_team_name()}]\n"
        f"{get_current_teammate_line()}"
        f"{functions.get_inherited_rewards_line()}"
        f"{get_updates()}"
        f"{take_dev_notice()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[BUY]"),
            console_prompt.PromptNumeratedOption("[STOCK MARKET]"),
            console_prompt.PromptNumeratedOption("[CONFISCATION]"),
            console_prompt.PromptNumeratedOption("[ARMORY INVENTORY]"),
            console_prompt.PromptNumeratedOption("[COSMETIC & EQUIPMENT]"),
            console_prompt.PromptNumeratedOption("[REGISTER WEAPONS IN USE]"),
            console_prompt.PromptNumeratedOption("[SEE SETTINGS]"),
            console_prompt.PromptNumeratedOption("[REPORT CLEARANCE]"),
            console_prompt.PromptNumeratedOption("[OUTPOSTS]"),
            console_prompt.PromptNumeratedOption("[JOBS OFFERINGS]"),
            console_prompt.PromptNumeratedOption("[TEAMMATE: NONE]"),
            console_prompt.PromptNumeratedOption("[SEE RULES]"),
            console_prompt.PromptNumeratedOption("[MY OPERATOR DIED]"),
            console_prompt.PromptNumeratedOption("[STATISTICS]"),
            console_prompt.PromptNumeratedOption("[TIPPS]"),
            console_prompt.PromptNumeratedOption("[RESET SAVE DATA]"),
            console_prompt.PromptNumeratedOption("[EXIT GAME]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.MARK_AS_READ
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("m"), userInput.CharCondition("w"), userInput.CharCondition(DEV_COMMAND)]}