from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import REGISTER_HEADSHOTS_PIVOT, REGISTER_KILLS_PIVOT
from ..bcolors import bcolors
import localdata, functions
from gamedata import region, teams

revive_price = "MED:240"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            if functions.check_score_values_price_buyable_rawstr(revive_price):
                functions.subtract_from_scores_rawstr(revive_price)
                functions.set_score("AS", 0)
                functions.set_score("BR", 0)

                localdata.unlocking_scoretable = []
                functions.load_unlocking_table()
                functions.reset_score_preound_valid()
                functions.reset_score_surpluses()
                functions.compute_scores()
                functions.update_job_and_offerings()
                functions.unblock_unlockings()
                functions.update_rules_text()

                functions.save_localdata_to_file()

                localdata.cqc_current = 0
                localdata.cqc_pivot_is_set = False
                localdata.weapons_instruction_pending = True
                REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
                REGISTER_HEADSHOTS_PIVOT.next_id = "RMU_OPERATOR_DIED_WEAPONS"
                self.next_prompt_id = "REGISTER_KILLS_PIVOT"
            else:
                localdata.kills_pivot_is_set = False
                localdata.headshots_pivot_is_set = False
                localdata.cqc_current = 0
                localdata.cqc_pivot_is_set = False
                localdata.job_offerings = []
                localdata.job_offerings_notification = False
                localdata.score = []
                localdata.score_surpluses = []
                localdata.unlocking_scoretable = []
                localdata.changed_unlockings = []
                localdata.team_offerings = []
                localdata.current_rules_text = []
                localdata.selling_cart = []
                localdata.current_teammates = []
                localdata.weapons_confiscation_cart = []
                localdata.weapons_storage = []
                localdata.registered_outposts = []
                localdata.current_team_id = teams.NO_TEAM

                functions.load_score()

                functions.reset_score_preound_valid()
                functions.reset_score_surpluses()

                functions.load_unlocking_table()
                functions.update_job_and_offerings()
                functions.unblock_unlockings()
                functions.update_rules_text()

                functions.save_localdata_to_file()

                localdata.weapons_instruction_pending = True
                REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
                self.next_prompt_id = "REGISTER_KILLS_PIVOT"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def recieve_current_spawn_location():
    region_id = localdata.spawn_region
    dscore = region.data
    drlen = region.R_LENGTH
    return dscore[region_id*drlen+region.C_NAME]

#mandatory
msg = [
    lambda:
        f"{functions.get_score_overview_death_screen_string()}\n"
        ".................\n"
        f"Spawn region: {recieve_current_spawn_location().upper()}\n"
        "---STEPS--------------------------------------------\n"
        "1. Teleport to Biwak in the region\n"
        "2. Go to inventory and check for any intel grenades and throw them away\n"
        "3. Open Biwak tent\n"
        "4. Sell all items in inventory\n"
        "5. Insert current kills and headshots stats\n"
        "6. Go to menue and apply all pending changes to be made\n"
        "7. If possible use CheatEngine to reset your ammunition\n"
        "---NOTICE-------------------------------------------\n"
        f"If you have still {revive_price} available you will pay this amount\n"
        "of scoretype so that you will not have to lose all your savefile\n"
        ".................\n"
        "PRESS CONTINUE"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}