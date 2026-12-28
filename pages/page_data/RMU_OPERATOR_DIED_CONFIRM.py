from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions, localdata

def pay_notice() -> str:
    if localdata.rebel_active:
        return ""
    # last squad of the squad phase: no revive is possible
    if localdata.squad_phase and set(localdata.squads_alive) <= {localdata.current_squad_id}:
        if localdata.rebel_stash:
            return "This is your last squad. No revive is paid, you continue as the rebel.\n"
        return "This is your last squad. No revive is possible, your savefile will be reset.\n"
    from .RMU_OPERATOR_DIED_MAIN import is_final_capture
    if is_final_capture():
        return "Skell Tech will not let you go again. No revive is possible, your savefile will be reset.\n"
    return "You will pay MED:240. Otherwise your savefile will be reset.\n"

def score_line() -> str:
    '''The score only matters for the revive price: no score line when no revive is possible.'''
    if "will pay" in pay_notice():
        return f"{functions.get_score_overview_death_screen_string()}\n"
    return ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "y":
            # the dead person is gone with his bivouac: whoever plays on starts at the spawn region,
            # so no region question and no stale bivouac/current region
            localdata.bivouac_region = -1
            localdata.current_region = -1
            self.next_prompt_id = "RMU_OPERATOR_DIED_MAIN"
        if result.result == "n":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        f"{score_line()}"
        "!!! OPERATOR DIED !!!\n"
        ".................\n"
        "ARE YOU SURE YOUR OPERATOR DIED?\n"
        f"{pay_notice()}"
        ".................\n"
        "ARE YOU SURE?"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("ARE YOU SURE?"),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.YES,
            console_prompt.templates.PromptKeyOptionsTemplate.NO
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
