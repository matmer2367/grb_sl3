from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import scoretypes, teams, unlocking_types

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            functions.save_localdata_to_file()
            self.next_prompt_id = "RMU_EXIT_MESSAGE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "RMU_PERMITTED_BUY"
        if result.result == 1:
            self.next_prompt_id = "RMU_SELL_RESSOURCE_MAIN"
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
            self.next_prompt_id = "RMU_OUTPOST_REGISTER_1"
        if result.result == 8:
            self.next_prompt_id = "RMU_OPERATION_CONF_OUTPOSTS"
        if result.result == 9:
            self.next_prompt_id = "RMU_JOB_OFFERINGS_MAIN"
        if result.result == 10:
            self.next_prompt_id = "RMU_SEE_RULES"
        if result.result == 11:
            self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
        if result.result == 12:
            self.next_prompt_id = "RMU_EXIT_MESSAGE"
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_score_table():
    str = ""
    dscore = localdata.score
    drlen = localdata.SCORE_R_LENGTH
    dsize = dscore.__len__() // drlen

    for i in range(dsize):
        name = dscore[i*drlen+localdata.SCORE_C_TYPE_CODE]
        value = dscore[i*drlen+localdata.SCORE_C_NUM_VALUE]
        visible = scoretypes.data[i*scoretypes.R_LENGTH+scoretypes.C_VISIBLE]
        if visible:
            str += f"{name}:".ljust(6,".")+f"{value}\n"
    return str

def get_updates():
    str = ""
    if functions.get_changed_unlockings_type_filters(unlocking_types.COSMETIC, unlocking_types.COSMETIC_RANDOM_PER_UNLOCK).__len__() > 0:
        str += "- You have pending cosmetic changes to adapt\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.SETTING).__len__() > 0:
        str += "- You have pending changes to make for settings\n"
    if functions.get_changed_unlockings_type_filters(unlocking_types.ITEM_BUY_PERMISSION, unlocking_types.WEAPON_BUY_PERMISSION).__len__() > 0:
        str += "- You can buy new items or weapons now\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.RULE_IN_TEXT).__len__() > 0:
        str += "- There are new changes in rules\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.VEHICLE_TO_SPAWN).__len__() > 0:
        str += "- You can buy spawn new vehicles now\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.CLASS_TO_USE).__len__() > 0:
        str += "- You have to use a new class now\n"
    if functions.get_changed_unlockings_type_filter(unlocking_types.WEAPON_ATTACHEMENT_PERSMISSON).__len__() > 0:
        str += "- You can upgrade your weapons with new attachements now\n"
    if localdata.job_offerings_notification:
        str += "- You have new job offerings\n"
    
    return str

#mandatory
msg = [
    lambda:
        f"{recieve_current_score_table()}"
        "......\n"
        f"CURRENT TEAM: [{teams.data[localdata.current_team_id*teams.R_LENGTH+teams.C_NAME].upper()}]\n"
        f"{get_updates()}"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[BUY]"),
            console_prompt.PromptNumeratedOption("[SELL RESSOURCES]"),
            console_prompt.PromptNumeratedOption("[CONFISCATION]"),
            console_prompt.PromptNumeratedOption("[ARMORY INVENTORY]"),
            console_prompt.PromptNumeratedOption("[COSMETIC & EQUIPMENT]"),
            console_prompt.PromptNumeratedOption("[SEE SETTINGS]"),
            console_prompt.PromptNumeratedOption("[REPORT CLEARANCE]"),
            console_prompt.PromptNumeratedOption("[REGISTER OUTPOST]"),
            console_prompt.PromptNumeratedOption("[OPERATION MODE]"),
            console_prompt.PromptNumeratedOption("[JOBS OFFERINGS]"),
            console_prompt.PromptNumeratedOption("[SEE RULES]"),
            console_prompt.PromptNumeratedOption("[MY OPERATOR DIED]"),
            console_prompt.PromptNumeratedOption("[EXIT GAME]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}