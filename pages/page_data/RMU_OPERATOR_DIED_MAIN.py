from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from pages.page_data import REGISTER_HEADSHOTS_PIVOT, REGISTER_KILLS_PIVOT
from ..bcolors import bcolors
import localdata, functions
from gamedata import region, teams, teammates
from pages.page_data import RMU_CAPTURED, RMU_EXILED, RMU_FINAL_REPORT, RMU_NEW_GAME_STEPS, RMU_TELEPORT_NOTICE, RMU_WORLD_CHANGE_NOTICE, RMU_OPERATOR_DIED_STEPS

revive_price = "MED:240"
EXILE_MIN_CL = 1000
EXILE_LOSS_PERCENT = 30
MAX_CAPTURES = 2   # survivals as prisoner while no squad knows the player; the next death is the real one

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            steps_follow = not localdata.rebel_active and not is_last_squad()   # the steps come on their own screen, after the world parameter notice
            if exile_applies():
                old_unlockings = list(localdata.unlockings)
                apply_exile()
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
                RMU_EXILED.step = 0
                self.next_prompt_id = route_with_steps(old_unlockings, "RMU_EXILED", steps_follow)
                return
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
                old_unlockings = list(localdata.unlockings)
                if not captured:
                    if not localdata.squad_phase:   # in the squad phase the exile stays (it decides which squads are visible)
                        localdata.exiled = False   # a new person: the exile belongs to the dead one
                    # a reload draws the random cosmetics again (= new person); a captured player keeps his identity
                    localdata.unlocking_scoretable = []
                    functions.load_unlocking_table()
                functions.reset_score_preound_valid()
                functions.reset_score_surpluses()
                functions.compute_scores()
                functions.update_job_and_offerings()
                functions.unblock_unlockings()
                functions.update_rules_text()
                if not captured:
                    localdata.loadout = {}   # the new person carries other weapons: they are registered again
                    functions.carry_previous_setup(old_unlockings)

                functions.save_localdata_to_file()

                functions.ask_counters_again()   # all three counters are entered again for the new person
                localdata.weapons_instruction_pending = True
                REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
                REGISTER_HEADSHOTS_PIVOT.next_id = "RMU_OPERATOR_DIED_WEAPONS"
                self.next_prompt_id = route_with_steps(old_unlockings, "RMU_CAPTURED" if captured else "REGISTER_KILLS_PIVOT", steps_follow)
            else:
                if squad_game_over and rebel_waiting():
                    # the operative lost his last squad, the rebel lives on: continue as the rebel (operative is gone)
                    old_unlockings = list(localdata.unlockings)
                    functions.operative_died()
                    functions.ask_counters_again()
                    RMU_TELEPORT_NOTICE.next_id = "REGISTER_KILLS_PIVOT"
                    self.next_prompt_id = RMU_WORLD_CHANGE_NOTICE.route(old_unlockings, "RMU_TELEPORT_NOTICE")
                    return
                # the last person dies: personal closing report (nothing about the island)
                all_dead = not other_person_alive()
                if not all_dead and localdata.rebel_active:
                    # the rebel is dead, the operative lives: back to the main story. The dead person is NOT reset first,
                    # so the cosmetics/settings comparison uses what he really looked like.
                    old_unlockings = list(localdata.unlockings)
                    functions.rebel_died()
                    functions.ask_counters_again()
                    RMU_TELEPORT_NOTICE.next_id = "REGISTER_KILLS_PIVOT"
                    self.next_prompt_id = RMU_WORLD_CHANGE_NOTICE.route(old_unlockings, "RMU_TELEPORT_NOTICE")
                    return
                steps_first = all_dead and is_last_squad()   # no steps were shown on the last-squad death screen
                if all_dead:
                    RMU_FINAL_REPORT.stats = {
                        "rounds": localdata.round_number, "captures": localdata.captures,
                        "rebel": localdata.rebel_active or bool(localdata.rebel_stash) or localdata.rebel_unlocked or localdata.rebel_retired,
                        "rebel_act": 3 if localdata.rebel_retired else (localdata.rebel_act if localdata.rebel_active else (localdata.rebel_stash or {}).get("rebel_act", 0)),
                        "squads": localdata.squad_phase or localdata.teams_destroyed,
                    }
                old_unlockings = list(localdata.unlockings)
                localdata.loadout = {}   # registered weapons belong to the dead person
                functions.ask_counters_again()   # all three counters are entered again for the next person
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
                localdata.exiled = False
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
                functions.carry_previous_setup(old_unlockings)

                functions.save_localdata_to_file()

                localdata.weapons_instruction_pending = True
                REGISTER_KILLS_PIVOT.next_id = "REGISTER_HEADSHOTS_PIVOT"
                if final_capture:
                    RMU_CAPTURED.variant = MAX_CAPTURES
                    after = "RMU_CAPTURED"
                else:
                    after = "REGISTER_KILLS_PIVOT"
                after = route_with_steps(old_unlockings, after, steps_follow)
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
                    if steps_first and not final_capture:
                        # total reset: the start steps are the first instruction of the new game
                        RMU_NEW_GAME_STEPS.next_id = after
                        after = "RMU_NEW_GAME_STEPS"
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

def exile_applies() -> bool:
    '''Once, before the raid: a NoTeam player with enough CL is exiled instead of dying (priority over capture/revive).'''
    return (localdata.current_team_id == teams.NO_TEAM and not localdata.exiled and not localdata.teams_destroyed
            and not localdata.squad_phase and not localdata.rebel_active
            and (functions.get_score_value("CL") or 0) >= EXILE_MIN_CL)

def apply_exile():
    '''Takes a share of the resources, all CL, and abandons the player on a random small island (Sector 1/2/3).'''
    import random
    for code in ("TCH", "CNTR", "MED"):
        v = functions.get_score_value(code) or 0
        functions.set_score(code, v - v * EXILE_LOSS_PERCENT // 100)
    functions.set_score("CL", 0)
    localdata.exiled = True
    sector = random.choice([region.SECTOR_01, region.SECTOR_02, region.SECTOR_03])
    localdata.spawn_region = sector
    localdata.current_region = sector
    localdata.bivouac_region = -1

def route_with_steps(old_unlockings: list, target: str, steps_follow: bool) -> str:
    '''World parameter notice first (if anything changed), then the steps (sell items ...), then the target.'''
    if steps_follow:
        RMU_OPERATOR_DIED_STEPS.next_id = target
        target = "RMU_OPERATOR_DIED_STEPS"
    return RMU_WORLD_CHANGE_NOTICE.route(old_unlockings, target)

def other_person_alive() -> bool:
    '''Only the rebel is played and the frozen operative still has a squad (or is not in squad phase): he lives on.'''
    st = localdata.rebel_stash
    if not localdata.rebel_active or not st:
        return False
    return not (st.get("squad_phase") and not st.get("squads_alive"))

def rebel_waiting() -> bool:
    '''The operative is played and the rebel lives in the stash.'''
    return not localdata.rebel_active and bool(localdata.rebel_stash)

def is_last_squad() -> bool:
    '''Squad phase and the current squad is the only one left.'''
    return localdata.squad_phase and not localdata.rebel_active and set(localdata.squads_alive) <= {localdata.current_squad_id}

def is_final_capture() -> bool:
    '''No squad yet and all captures used up: this death is final, no revive price is involved.'''
    return localdata.teams_destroyed and not localdata.squad_phase and not localdata.rebel_active and localdata.captures >= MAX_CAPTURES

def death_notes() -> str:
    if is_last_squad() and rebel_waiting():
        return ("LAST SQUAD: Skell Tech wipes out your last squad. This is the end of this operative.\n"
                "The rebel lives on: you continue as the rebel.\n"
                "---NOTICE-------------------------------------------\n"
                "No revive is paid, the operative is gone for good.\n")
    if is_last_squad():
        return ("LAST SQUAD: Skell Tech wipes out your last squad. This is the end of this person.\n"
                "No revive is possible, your savefile is lost.\n"
                "---NOTICE-------------------------------------------\n")
    if is_final_capture():
        return (f"{no_squad_notice()}"
                "---NOTICE-------------------------------------------\n"
                "No revive is possible, your savefile is lost.\n")
    return (f"{'SQUAD PHASE: Skell Tech wipes out your squad. Choose from the remaining squads afterwards.' + chr(10) if localdata.squad_phase else ''}"
            f"{squad_loss_notice()}"
            f"{no_squad_notice()}"
            "---NOTICE-------------------------------------------\n"
            f"If you have still {revive_price} available you will pay this amount\n"
            "of scoretype so that you will not have to lose all your savefile\n")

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
    return ("!!! THE CIVILIAN DIED !!!\n"
            ".................\n"
            "The civilian is gone.\n"
            "You continue as the operator.\n"
            ".................\n"
            "PRESS CONTINUE")

def last_squad_text() -> str:
    '''No revive and no new start steps: no score line, no spawn steps.'''
    return ("!!! LAST SQUAD WIPED OUT !!!\n"
            ".................\n"
            f"{death_notes()}"
            ".................\n"
            "PRESS CONTINUE")

def steps_text() -> str:
    return (f"Spawn region: {recieve_current_spawn_location().upper()}\n"
            "---STEPS--------------------------------------------\n"
            f"1. {functions.teleport_text()}\n"
            "2. Go to inventory and check for any intel grenades and throw them away\n"
            "3. Open Biwak tent\n"
            "4. Sell all items in inventory\n"
            "5. Insert current kills and headshots stats\n"
            "6. Go to menue and apply all pending changes to be made\n"
            "7. If possible use CheatEngine to reset your ammunition\n")

msg = [
    lambda:
        rebel_death_text() if localdata.rebel_active else
        last_squad_text() if is_last_squad() else
        f"{'' if is_final_capture() else functions.get_score_overview_death_screen_string() + chr(10)}"
        ".................\n"
        f"{death_notes()}"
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