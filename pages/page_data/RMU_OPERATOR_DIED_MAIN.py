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

import random as _random

FIRST_BACKSTORY = (
    "You worked for years for this group of firms, on the Skell Tech side: contracts, quotas, deliveries,\n"
    "and orders nobody was allowed to question. You saw what the firms did to the region and to the people\n"
    "who stood in their way. One morning you had had enough and walked toward the gate with your badge in hand.\n"
    "Two guards blocked the way. The first grabbed your collar, you drove your elbow into his face and felt his nose break.\n"
    "The second swung a baton, it tore your sleeve and opened your thigh. You took the baton, hit his knee,\n"
    "and he went down screaming. You ran, bleeding, into Sinking Country and did not stop until dawn.\n"
    "There you built a hut at the edge of the wilds and live from hunting, fishing and what the land gives.\n"
    "Your clothes were torn in that fight and later in the thorns, and your trousers still carry the blood stains, yours and theirs.\n"
    "Skell Tech has not forgotten you. Sooner or later someone from the old days will find your trail.\n")

BACKSTORIES = [
    "You were a logistics clerk for the group and stamped thousands of shipment papers. Then came a crate\n"
    "you were not supposed to see, and you knew what was in it. You quit that night. At the loading dock a foreman\n"
    "stepped in front of you with a crowbar. You ducked the first swing, rammed him into a pallet of crates,\n"
    "and pinned his arm until the crowbar fell. Then you ran into the swamps of Sinking Country.\n"
    "You live on an old fishing boat now, hunt ducks, and keep away from every radio.\n"
    "Your clothes were torn in the fight, and the blood stains on your trousers never washed out.\n",
    "You were a field technician for Skell Tech and repaired antennas and sensors all over the region.\n"
    "When the sensors were used to hunt people, you turned in your badge. The guards at the depot tried to hold you.\n"
    "You swung your heavy tool bag into the first one, broke free, and took a punch from the second that split your lip.\n"
    "You answered with a wrench to his shoulder and slipped through a hole in the fence.\n"
    "Now you live in a hut on a hill in Sinking Country and fix lamps and pumps for the farmers.\n"
    "Your work clothes were shredded in the brawl and on the barbed wire. Blood stains still mark your trousers.\n",
    "You were a security guard for the group and followed orders for years. One night you were told to look away\n"
    "while something was carried out of a warehouse, and you did not. You left the next day, but your old colleagues\n"
    "came after you. Three of them caught up at a dark railway crossing. You knew their moves, and they knew yours.\n"
    "You broke one man's wrist, threw the second into the gravel, and took a kick to the ribs from the third before he fled.\n"
    "Since then you live in the pine forests of Sinking Country and never sit with your back to a door.\n"
    "Your uniform was ripped in the scuffle, and your trousers still show dark blood stains.\n",
    "You kept the books of a group firm. You saw where the money went, and which payments never had a name behind them.\n"
    "You emptied your desk and walked out, but two men from the firm waited in the parking lot.\n"
    "One grabbed your bag of papers. You hit him with it, and the other tackled you onto the asphalt.\n"
    "You bit, kicked and clawed until he let go, and you fled with a torn jacket and a bleeding knee.\n"
    "Now you hide in the wetlands of Sinking Country and write the village accounts for free.\n"
    "Your clothes were torn in the fight and later by thorns. The blood stains on your trousers have faded but never left.\n",
    "You were a courier for the group and knew every road, bridge and checkpoint of the region. You grew tired\n"
    "of carrying packages you could not ask about. A patrol stopped you at a checkpoint and wanted to search your van.\n"
    "You floored the gas, they fired, and the van hit the barrier. You crawled out, fought off the first soldier\n"
    "with a tire iron and slammed a car door on the hand of the second.\n"
    "You escaped on foot into the woods of Sinking Country and learned to walk where no road goes.\n"
    "Your clothes were torn in the crash and the struggle, and your trousers still carry the blood stains from that day.\n",
    "You were a cook in a canteen of the group. You fed guards and managers and heard everything they said.\n"
    "After the day you heard a plan to burn down a village, you took off your apron for good.\n"
    "In the kitchen two guards blocked the back door. You threw a pot of boiling water at the first, he screamed and dropped,\n"
    "and you hit the second over the head with a cast iron pan. You left through the bins and vanished.\n"
    "Now you cook for a small camp of hermits in Sinking Country and forage mushrooms and berries.\n"
    "Your clothes were ripped in the brawl and later in the briars. Blood stains are still on your trousers.\n",
    "You were a pilot for a group firm and flew cargo you never checked. One day you opened a crate and saw weapons.\n"
    "The co-pilot drew a gun and said you would hand the plane over to the firm. You fought him in the cockpit.\n"
    "A shot went into the ceiling, you wrested the gun away, and in the struggle the plane went down over Sinking Country.\n"
    "You crawled from the wreck with a broken leg and a cut across your side. Farmers found you and nursed you back.\n"
    "You built a cabin near the wreck and never went back to the firm.\n"
    "Your clothes were torn in the fight and the crash, and your trousers still have blood stains.\n",
    "You worked in the personnel office of the group and signed hundreds of hires and dismissals. When your own name\n"
    "was on a list of people to be 'let go', you left first. Security saw you in the corridor and chased you down the stairs.\n"
    "On the landing you turned, shoved the first man over the railing, and ducked under the second one's fist.\n"
    "You broke his nose with a stapler and ran out into the night, across fields, toward Sinking Country.\n"
    "You live under a false name in a cabin by a lake and tell everyone you used to be a teacher.\n"
    "Your clothes were torn, and dried blood still stains your trousers.\n",
    "You were a chemist in a lab of Skell Tech. You saw what the results were used for and refused to sign off the last batch.\n"
    "They tried to keep you in the lab by force. Two men pinned you against the bench and you smashed a flask on the floor.\n"
    "Acid hissed, they jumped back, and you kicked one of them down and ran out of the door.\n"
    "Acid burns on your hands, a cut on your leg, and the road to Sinking Country ahead of you.\n"
    "Today you brew herbal remedies there and the villagers trust you with their fevers.\n"
    "Acid and glass tore your clothes. Your trousers show blood stains you could not scrub out.\n",
    "You were a driver for a manager of the group and heard a lot in the back seat. You understood that you were a witness,\n"
    "not an employee, the day the bodyguards took you to a quiet lot. They were supposed to silence you.\n"
    "You hit the first with the car door, took a blow to the jaw from the second, and grabbed his gun arm.\n"
    "A shot hit the window, you twisted the gun free, threw it into the bushes, and ran.\n"
    "With a tent, a knife and an old map you went to Sinking Country. You trap and fish there.\n"
    "Your clothes were torn in the fight, and blood stains remain on your trousers.\n",
]

_backstory_idx = -1

RESISTANCE_LINES = [
    "A contact of the secret resistance found your hut, patched your wounds and gave you clean, sturdy clothes, food, medicine and a radio.\n",
    "The secret resistance took you in after the dock fight. They gave you fresh clothes, dry boots, canned food and a place to sleep.\n",
    "Rebels of the secret resistance found you in the wilds. They gave you proper clothes, bandages, a water filter and ammunition.\n",
    "You joined the secret resistance. They gave you new clothes, a warm bed, rations and a few tools to survive.\n",
    "The secret resistance watched you for weeks, then gave you clothes, food and medicine. You joined them.\n",
    "A resistance cell pulled you out of the wilds, gave you new clothes and supplies, and asked for your help in return.\n",
    "You joined the secret resistance. They gave you clean clothes, rations, medicine and a safe route through the swamps.\n",
    "The secret resistance sent you clothes, food, medicine and a map of safe hideouts. You accepted and joined them.\n",
    "A courier of the secret resistance found you and handed over new clothes, supplies and a pass for their hideouts.\n",
    "You joined the secret resistance, who gave you fresh clothes, food, a first aid kit and a place by their fire.\n",
    "The secret resistance gave you clothes, medicine, food and a roof over your head. You work for them now.\n",
]

def _modern_clothing() -> bool:
    '''True once the CL threshold for more modern clothing (CL >= 500) is reached. Reads the CL score directly, so it also works after the exile.'''
    try:
        cl = functions.get_score_value("CL")
        return cl is not None and cl >= 500
    except Exception:
        return False

def _with_clothing(story: str, idx: int) -> str:
    '''Below the CL threshold the clothes are torn and bloodied. From the threshold on the secret resistance supplied clothes and gear.'''
    if not _modern_clothing():
        return story
    lines = story.split("\n")
    for i in range(len(lines) - 1, -1, -1):
        low = lines[i].lower()
        if "blood" in low and any(w in low for w in ("torn", "ripped", "tore", "shredded")):
            lines[i] = RESISTANCE_LINES[idx + 1].rstrip("\n")
            break
    return "\n".join(lines)

def backstory_text() -> str:
    '''Pre-wipe lore: the first character, and every later one, is a former employee of the firm group who withdrew to Sinking Country.'''
    if localdata.teams_destroyed or localdata.squad_phase or localdata.rebel_active:
        return ""
    story = FIRST_BACKSTORY if _backstory_idx < 0 else BACKSTORIES[_backstory_idx]
    return "---BACKGROUND---------------------------------------\n" + _with_clothing(story, _backstory_idx) + ".................\n"

def next_backstory() -> None:
    '''Called when a page with the background is left: the next character gets a different story.'''
    global _backstory_idx
    choices = [i for i in range(len(BACKSTORIES)) if i != _backstory_idx]
    _backstory_idx = _random.choice(choices)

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