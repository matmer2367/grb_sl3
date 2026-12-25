from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import scoretypes
import functions
import localdata
from ..bcolors import bcolors
from . import REGISTER_KILLS_PIVOT, REGISTER_CQC_PIVOT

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
                self.next_prompt_id = "REGISTER_KILLS_PIVOT"
            elif not localdata.cqc_pivot_is_set:
                REGISTER_CQC_PIVOT.next_id = functions.pivots_done_next_page()
                self.next_prompt_id = "REGISTER_CQC_PIVOT"
            else:
                self.next_prompt_id = functions.start_page_after_load()
        
        if result.result == "r":
            functions.load_localdata_from_file()
            functions.reload_unlocking_table_keep_identity()
            functions.update_job_and_offerings()
            functions.unblock_unlockings()
            functions.update_rules_text()

            if not localdata.kills_pivot_is_set:
                localdata.weapons_instruction_pending = True
                self.next_prompt_id = "REGISTER_KILLS_PIVOT"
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

message = lambda: "PRESS C TO START"

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.RELOAD_SCORETABLE
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}