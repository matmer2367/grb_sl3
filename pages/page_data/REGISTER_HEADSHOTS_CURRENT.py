import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from ..bcolors import bcolors
from gamedata import scoretype_per_round_effects, scoretypes
from pages.page_data import RMU_SELL_SUMMARY

def get_scores_dict() -> dict:
    return dict(zip(localdata.score[::2], localdata.score[1::2]))

def fill_sell_summary(scores_before: dict, surpluses: dict, sources: list = ()):
    """Earned = surplus for per-round scores (they are reset), otherwise the change of the total"""
    per_round = {}
    d = scoretypes.data
    for i in range(d.__len__() // scoretypes.R_LENGTH):
        per_round[d[i*scoretypes.R_LENGTH+scoretypes.C_CODE]] = d[i*scoretypes.R_LENGTH+scoretypes.C_PER_ROUND_VALID]

    scores_after = get_scores_dict()
    earned = []
    for code, after in scores_after.items():
        if per_round.get(code):
            value = surpluses.get(code, 0)
        else:
            value = after - scores_before.get(code, 0)
        earned.append((code, value, after))

    RMU_SELL_SUMMARY.earned = earned
    RMU_SELL_SUMMARY.sources = list(sources)
    RMU_SELL_SUMMARY.kills_gained = localdata.kills_surplus
    RMU_SELL_SUMMARY.headshots_gained = localdata.headshots_surplus

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "r":
            from pages.page_data import RMU_MARKET
            RMU_MARKET.undo_sale()
            self.next_prompt_id = "RMU_MARKET"
            return
        if result.result == "c":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        localdata.headshots_surplus = result.result - localdata.headshots_current
        localdata.headshots_current = result.result

        lib_score = functions.get_score_value("LB")
        raw = localdata.headshots_surplus*10

        # temporary values (e.g. PK) only live during this calculation
        # PK = ((headshots + CQC kills) / (headshots + CQC kills + normal kills)) ^ 1.5
        # The game counts CQC kills as kills too, so they are taken out of the normal kills.
        counter = localdata.headshots_surplus + localdata.cqc_surplus
        normal_kills = max(0, localdata.kills_surplus - counter)
        functions.compute_temp_values(counter, normal_kills)

        # order: 1) split the raw gain by PK, 2) the Liberation bonus only works on the BR part
        #   MLK = raw * PK            (almost only headshots)
        #   BR  = raw * (1 - PK)      (sloppy play: normal kills between the headshots) + LB bonus
        # The bonus LB*50/BR grows when BR shrinks, so it is capped (denominator min 10) and fades out below 10 BR.
        pk = functions.get_temp_value("PK", 0)
        br_part = raw * (1 - pk)
        mlk_part = raw * pk
        if br_part > 0:
            base = max(br_part, 10)
            bonus = (scoretype_per_round_effects.data[5](lib_score, base) - base) * min(1.0, br_part / 10)
            br_part += bonus
        functions.add_score_surplus("BR", br_part, "KILLS / HEADSHOTS")
        functions.add_score_surplus("MLK", mlk_part, "KILLS / HEADSHOTS")

        # payouts and the production of the own firms belong to this report
        functions.spy_intel_tick()
        functions.pay_dividends()
        functions.own_tick()

        # remember the state for the sell summary
        scores_before = get_scores_dict()
        surpluses = dict(zip(localdata.score_surpluses[::2], localdata.score_surpluses[1::2]))
        sources = list(functions.score_sources)

        #finalize
        from pages.page_data import RMU_MARKET
        RMU_MARKET.log_pending_stats()
        functions.reset_score_preound_valid()
        functions.add_surpluses_to_scores()
        functions.reset_score_surpluses()
        functions.compute_scores()
        functions.update_job_and_offerings()
        # teammates (and their headsets) only last for this round: clear them before unlockings are recalculated
        # (in the squad phase the teammate is a permanent friend of the squad and stays)
        had_teammates = localdata.current_teammates.__len__() > 0 and not localdata.squad_phase
        if not localdata.squad_phase:
            localdata.current_teammates.clear()
        # count the report first so squad stages / the white hair apply right away
        RMU_SELL_SUMMARY.hair_turned_white = functions.age_person_after_report()
        functions.unblock_unlockings()

        localdata.round_number += 1
        functions.recover_market_saturation()
        functions.snapshot_buyer_growth()

        fill_sell_summary(scores_before, surpluses, sources)
        functions.clear_temp_values()

        if had_teammates:
            RMU_SELL_SUMMARY.next_id = "RMU_NEW_TEAMMATE_NOTIFY_DEEQUIP"
        else:
            RMU_SELL_SUMMARY.next_id = "RMU_MENUE"
        new_firms = functions.found_new_firms()
        if new_firms and not localdata.rebel_active:
            from pages.page_data import RMU_FIRM_FOUNDED
            RMU_FIRM_FOUNDED.firms = new_firms
            RMU_FIRM_FOUNDED.next_id = RMU_SELL_SUMMARY.next_id
            RMU_SELL_SUMMARY.next_id = "RMU_FIRM_FOUNDED"
        takeovers = functions.skell_takeover_roll()
        takeovers += [e for e in functions.giants_counter_roll() if not any(t[0] == e[0] for t in takeovers)]
        takeovers += functions.firm_crisis_roll()
        appeared = functions.found_replacement_firms()
        functions.unlock_help_for_events(takeovers)
        if takeovers:
            offers = [b for b, kind in takeovers if kind == "offer" and not localdata.rebel_active]   # the rebel owns no shares to sell
            takeovers = [e for e in takeovers if e[1] != "offer"]
            if offers:
                from pages.page_data import RMU_FIRM_OFFER
                RMU_FIRM_OFFER.offers = offers
                RMU_FIRM_OFFER.next_id = RMU_SELL_SUMMARY.next_id
                RMU_SELL_SUMMARY.next_id = "RMU_FIRM_OFFER"
            if takeovers:
                from pages.page_data import RMU_FIRM_TAKEOVER
                RMU_FIRM_TAKEOVER.events = takeovers
                RMU_FIRM_TAKEOVER.next_id = RMU_SELL_SUMMARY.next_id
                RMU_SELL_SUMMARY.next_id = "RMU_FIRM_TAKEOVER"
        appeared += functions.spawn_newgen_firms()
        appeared = [b for b in appeared if b is not None]
        if appeared:
            from pages.page_data import RMU_FIRM_NEWS
            RMU_FIRM_NEWS.firms = appeared
            RMU_FIRM_NEWS.next_id = RMU_SELL_SUMMARY.next_id
            RMU_SELL_SUMMARY.next_id = "RMU_FIRM_NEWS"
        detection = functions.rebel_detection_roll()
        if detection:
            from pages.page_data import RMU_REBEL_DETECTED
            RMU_REBEL_DETECTED.start(detection, RMU_SELL_SUMMARY.next_id)
            RMU_SELL_SUMMARY.next_id = "RMU_REBEL_DETECTED"
        self.next_prompt_id = "RMU_SELL_SUMMARY"

        functions.save_localdata_to_file()

    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "What is the number of headshot kills currently?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999), userInput.CharCondition("r")]}