from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list
from gamedata import teams, buyers
import functions

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_TIPPS"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

# What each job (team) is specialized in. The requirements are read from gamedata/teams.py.
# EDIT THE TEXTS HERE ONLY.
SPECIALTIES = {
    teams.POLICE_SCOUT: (
        "a quiet, civil run: avoid fights, keep BR and AS low, build up cloth and civil score",
        "brutal or aggressive play, every kill pushes BR and AS up",
        "police patch (Auroa), class technique (base unlock, no score needed), syringes heal injuries (MED 1200, MED/(MLK+BR) >= 2)",
    ),
    teams.REBELLION_ASSAULT: (
        "your first job: it needs only CV 250, so it fits the early game and a player who is just starting",
        "a run with many brutal kills, it wants BR and AS low",
        "weapon SVD-63, main weapon slots, bandages (CL 350), cosmetics, class technique upgrades, partial health regeneration (CV 1000, CV/BR >= 2)",
    ),
    teams.SCOUT_ENGINEERS: (
        "a technology and support run: selling a lot (TCH) and healing your operator (MED)",
        "assault (AS): killing a lot without headshots pushes AS up",
        "EMP grenade mk.1 (TCH 1500), minimap detection cloud (TCH 7500), class technique upgrades",
    ),
    teams.TEAM_ECHELON: (
        "a balanced run with no specialty: you keep every score moderate and switch roles often",
        "a strict specialist: it does not reward one extreme playstyle",
        "class technique upgrade (CNTR/CV 7/5), original health regeneration (MED 1000, AS 800, MLK 300, MLK/BR >= 1)",
    ),
    teams.ECHELON_COUNTERMEASURE: (
        "a dedicated medic who stays civil: MED 1700 and CL are the core, BR must stay low",
        "brutality (BR) and kill-heavy runs",
        "change muzzle (BR 100, CNTR 2500), two cosmetic perks (CL 3500 and 4500), class technique upgrade, partial health regeneration (CV/BR >= 5)",
    ),
    teams.GOVERNMENT_AGENCY: (
        "kill-heavy runs without headshots: AS must be high compared to CV, the only job that wants this",
        "a civil run with a high CV, its requirement AS/CV >= 5 works against that",
        "class technique upgrade (CNTR/CV 2/5)",
    ),
}

# The role strength each job unlocks (the in-game class itself is not named here).
STRENGTHS = {
    teams.POLICE_SCOUT: "healing and reviving teammates, support in a fight",
    teams.REBELLION_ASSAULT: "all-round combat, strong in open fights",
    teams.SCOUT_ENGINEERS: "scouting with a drone: marking enemies and calling airstrikes",
    teams.TEAM_ECHELON: "stealth: staying undetected and moving quietly",
    teams.ECHELON_COUNTERMEASURE: "detection: seeing enemies through walls, silenced pistol",
    teams.GOVERNMENT_AGENCY: "long-range precision fire from a distance",
}

def _team_name(team_id: int) -> str:
    return teams.data[team_id*teams.R_LENGTH+teams.C_NAME].upper()

def _team_requirement(team_id: int) -> str:
    return teams.data[team_id*teams.R_LENGTH+teams.C_REQ_TEXT]

def build_jobs_items() -> list:
    items = []
    for team_id, (good, weak, unlocks) in SPECIALTIES.items():
        firm = buyers.job_firm_of(team_id)
        if firm >= 0 and not functions.firm_exists(firm):
            continue   # the job's firm is not on the market (yet / any more)
        items.append(
            f"{_team_name(team_id)}\n"
            f"- requires: {_team_requirement(team_id)}\n"
            f"- strength: {STRENGTHS[team_id]}\n"
            f"- best for: {good}\n"
            f"- weak at: {weak}\n"
            f"- unlocks: {unlocks}"
        )
    return items

def build_jobs_text() -> str:
    return text_list.format_list("JOBS (TEAMS)", build_jobs_items(), "NO JOBS ON THE MARKET YET", numbered=False)

#mandatory
msg = [
    lambda: build_jobs_text()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
