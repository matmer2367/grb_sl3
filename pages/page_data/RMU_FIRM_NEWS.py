from Prompt import InputHandler, console_prompt
from Prompt.userInput.Result import UserInputResult
import functions
import localdata
from gamedata import buyers

firms = []
next_id = "RMU_MENUE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = functions.next_page_after_chain_page(next_id)

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_text() -> str:
    out = "NEW FIRMS APPEARED ON THE MARKET:\n"
    for b in firms:
        if not functions.firm_exists(b):
            continue
        if buyers.is_offshore(b):
            lore = "A NEW FIRM FROM OVERSEAS. THE FEAR AFTER THE RAIDS HAS NOT REACHED THAT FAR, AND SKELL'S DRONES AND BASES DO NOT EITHER."
        elif localdata.round_number >= localdata.newgen_start + 4:
            lore = "A NEW CONTRACTOR HAS OPENED ITS DOORS."
        else:
            lore = "SOMEONE DARED TO START A BUSINESS AGAIN. AFTER THE RAIDS PEOPLE WERE TOO SCARED TO FOUND FIRMS, BUT THE FEAR IS FADING."
        out += f"  {buyers.name(b).upper()} - {lore}\n"
    out += "\nYOU CAN FIND THEM ON THE STOCKS PAGE.\n"
    return out

#mandatory
msg = [lambda: get_text()]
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
