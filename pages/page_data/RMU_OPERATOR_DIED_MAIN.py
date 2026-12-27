from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import REGISTER_HEADSHOTS_PIVOT, REGISTER_KILLS_PIVOT
from ..bcolors import bcolors
import localdata, functions
from gamedata import region, teams, teammates
from pages.page_data import RMU_CAPTURED, RMU_FINAL_REPORT, RMU_TELEPORT_NOTICE

revive_price = "MED:240"
MAX_CAPTURES = 2   # survivals as prisoner while no squad knows the player; the next death is the real one

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            # squad phase: Skell Tech wipes out the squad of the player. Without squads left the game is over.
            squad_game_over = False
            if localdata.squad_phase:
                functions.squad_destroyed()
                squad_game_over = localdata.squads_alive.__len__() == 0
            # in the squad phase the save is only lost when no squad is left (the revive price is paid if affordable)
            # no squad yet (nobody knows the player after the raid): if he can pay, he is captured and survives with
            # the same identity (no new random cosmetics), at most MAX_CAPTURES times. Then it is the real death.
            no_squad = localdata.teams_destroyed and not localdata.squad_phase
            final_capture = no_squad and localdata.captures >= MAX_CAPTURES
            captured = no_squad and not final_capture and functions.check_score_values_price_buyable_rawstr(revive_price)
            # the rebel cannot be revived: his death is final
            payable = functions.check_score_values_price_buyable_rawstr(revive_price) and not localdata.rebel_active
            if not squad_game_over and (localdata.squad_phase or (payable and not final_capture)):
                if functions.check_score_values_price_buyable_rawstr(revive_price):
                    functions.subtract_from_scores_rawstr(revive_price)
                functions.set_score("AS", 0)
                functions.set_score("BR", 0)

                if captured:
                    localdata.captures += 1
                    RMU_CAPTURED.variant = localdata.captures - 1
                if not captured:
                    # a reload draws the random cosmetics again (= new person); a captured player keeps his identity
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
                self.next_prompt_id = "RMU_CAPTURED" if captured else "REGISTER_KILLS_PIVOT"
            else:
                # the last person dies: personal closing report (nothing about the island)
                all_dead = not other_person_alive()
                if not all_dead and localdata.rebel_active:
                    # the rebel is dead, the operative lives: back to the main story. The dead person is NOT reset first,
                    # so the cosmetics/settings comparison uses what he really looked like.
                    functions.rebel_died()
                    RMU_TELEPORT_NOTICE.next_id = "RMU_MENUE"
                    self.next_prompt_id = "RMU_TELEPORT_NOTICE"
                    return
                if all_dead:
                    RMU_FINAL_REPORT.stats = {
                        "rounds": localdata.round_number, "captures": localdata.captures,
                        "rebel": localdata.rebel_active or bool(localdata.rebel_stash) or localdata.rebel_unlocked or localdata.rebel_retired,
                        "rebel_act": 3 if localdata.rebel_retired else (localdata.rebel_act if localdata.rebel_active else (localdata.rebel_stash or {}).get("rebel_act", 0)),
                        "squads": localdata.squad_phase or localdata.teams_destroyed,
                    }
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
                localdata.acked_unlockings = []
                localdata.team_offerings = []
                localdata.current_rules_text = []
                localdata.market_cart = []
                localdata.current_teammates = []
                localdata.weapons_confiscation_cart = []
                localdata.weapons_storage = []
                localdata.registered_outposts = []
                localdata.bivouac_region = -1
                localdata.current_team_id = teams.NO_TEAM
                localdata.squad_phase = False
                localdata.inherited_conditions = []
                localdata.teams_destroyed = False
                localdata.raid_round = -1000
                localdata.captures = 0
                localdata.rebel_act = 0
                localdata.cover_reports = 0
                localdata.squad_hint_seen = False
                localdata.squads_alive = []
                localdata.current_squad_id = -1

                functions.redistribute_shares()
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
                if final_capture:
                    RMU_CAPTURED.variant = MAX_CAPTURES
                    after = "RMU_CAPTURED"
                else:
                    after = "REGISTER_KILLS_PIVOT"
                if all_dead:
                    localdata.rebel_stash = {}
                    localdata.rebel_active = False
                    localdata.rebel_retired = False
                    localdata.rebel_unlocked = False
                    localdata.rebel_cooldown = 0
                    localdata.generated_squads = []
                    localdata.rebel_inherited_look = []
                    functions.register_generated_squads()
                    functions.save_localdata_to_file()
                    RMU_FINAL_REPORT.next_id = after
                    self.next_prompt_id = "RMU_FINAL_REPORT"
                else:
                    self.next_prompt_id = after

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

def other_person_alive() -> bool:
    '''Only the rebel is played and the frozen operative still has a squad (or is not in squad phase): he lives on.'''
    st = localdata.rebel_stash
    if not localdata.rebel_active or not st:
        return False
    return not (st.get("squad_phase") and not st.get("squads_alive"))

def no_squad_notice() -> str:
    if not localdata.teams_destroyed or localdata.squad_phase:
        return ""
    left = MAX_CAPTURES - localdata.captures
    if left > 0:
        return f"NO SQUAD YET: if you can pay, you survive as a prisoner and keep your identity ({left} time(s) left). Otherwise a new person begins.\n"
    return "NO SQUAD YET: Skell Tech will not let you go again. This death is final, a new person begins.\n"

def squad_loss_notice() -> str:
    if not localdata.squad_phase or not localdata.current_teammates:
        return ""
    names = ", ".join(teammates.data[i*teammates.R_LENGTH+teammates.C_NAME].upper() for i in localdata.current_teammates)
    return f"Your partner {names} falls with the squad. You lose him and have to choose a new squad.\n"

def recieve_current_spawn_location():
    region_id = localdata.spawn_region
    dscore = region.data
    drlen = region.R_LENGTH
    return dscore[region_id*drlen+region.C_NAME]

#mandatory
def rebel_death_text() -> str:
    return (f"{functions.get_score_overview_death_screen_string()}\n"
            ".................\n"
            "The civilian is gone.\n"
            "You continue as the squad operative.\n"
            ".................\n"
            "PRESS CONTINUE")

msg = [
    lambda:
        rebel_death_text() if localdata.rebel_active else
        f"{functions.get_score_overview_death_screen_string()}\n"
        ".................\n"
        f"Spawn region: {recieve_current_spawn_location().upper()}\n"
        "---STEPS--------------------------------------------\n"
        f"1. {functions.teleport_text()}\n"
        "2. Go to inventory and check for any intel grenades and throw them away\n"
        "3. Open Biwak tent\n"
        "4. Sell all items in inventory\n"
        "5. Insert current kills and headshots stats\n"
        "6. Go to menue and apply all pending changes to be made\n"
        "7. If possible use CheatEngine to reset your ammunition\n"
        f"{'SQUAD PHASE: Skell Tech wipes out your squad. Choose from the remaining squads afterwards.' + chr(10) if localdata.squad_phase else ''}"
        f"{squad_loss_notice()}"
        f"{no_squad_notice()}"
        "---NOTICE-------------------------------------------\n"
        f"If you have still {revive_price} available you will pay this amount\n"
        "of scoretype so that you will not have to lose all your savefile\n"
        ".................\n"
        "PRESS CONTINUE"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}