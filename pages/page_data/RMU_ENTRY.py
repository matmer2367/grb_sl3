from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import scoretypes
import functions
import localdata
from ..bcolors import bcolors
from . import REGISTER_KILLS_PIVOT, REGISTER_CQC_PIVOT, RMU_NEW_GAME_STEPS

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "quit"
        if result.result == "c":
            functions.load_score()
            functions.load_unlocking_table()
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()
            functions.load_localdata_from_file()
            if not localdata.kills_pivot_is_set:
                localdata.weapons_instruction_pending = True
                RMU_NEW_GAME_STEPS.next_id = "REGISTER_KILLS_PIVOT"
                self.next_prompt_id = "RMU_NEW_GAME_STEPS"
            elif not localdata.cqc_pivot_is_set:
                REGISTER_CQC_PIVOT.next_id = functions.pivots_done_next_page()
                self.next_prompt_id = "REGISTER_CQC_PIVOT"
            else:
                self.next_prompt_id = functions.start_page_after_load()
        
        if result.result == "r" and functions.peek_dev_mode():
            functions.load_localdata_from_file()
            functions.reload_unlocking_table_keep_identity()
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()

            if not localdata.kills_pivot_is_set:
                localdata.weapons_instruction_pending = True
                RMU_NEW_GAME_STEPS.next_id = "REGISTER_KILLS_PIVOT"
                self.next_prompt_id = "RMU_NEW_GAME_STEPS"
            elif not localdata.cqc_pivot_is_set:
                REGISTER_CQC_PIVOT.next_id = functions.pivots_done_next_page()
                self.next_prompt_id = "REGISTER_CQC_PIVOT"
            else:
                self.next_prompt_id = functions.start_page_after_load()

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory

RELOAD_KEY = console_prompt.templates.PromptKeyOptionsTemplate.RELOAD_SCORETABLE

def update_dev_keys() -> str:
    '''The reload key is a developer key: only visible in developer mode.'''
    if "pr" in globals():
        visible = RELOAD_KEY in pr.key_options
        if functions.peek_dev_mode() and not visible:
            pr.key_options.append(RELOAD_KEY)
        elif not functions.peek_dev_mode() and visible:
            pr.key_options.remove(RELOAD_KEY)
    return ""

def new_save_hint() -> str:
    '''A brand new player gets told right away which items to unlock in the game first.'''
    import os
    if os.path.exists(functions.SAVE_FILE) or os.path.exists(functions.SAVE_BACKUP_FILE):
        return ""
    from . import RMU_OWNED
    return RMU_OWNED.get_starter_hint_str(always=True) + "TICK WHAT YOU HAVE IN [OWNED ITEMS] (MAIN MENU).\n\n"

message = lambda: update_dev_keys() + new_save_hint() + "PRESS C TO START"

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}