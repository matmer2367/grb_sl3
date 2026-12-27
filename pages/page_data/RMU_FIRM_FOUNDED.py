from Prompt import InputHandler, console_prompt
from Prompt.userInput.Result import UserInputResult
import functions
from gamedata import buyers

firms = []
next_id = "RMU_MENUE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            self.next_prompt_id = next_id

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_text() -> str:
    out = "NEW FIRM FOUNDED BY YOU:\n"
    for b in firms:
        out += (f"  {buyers.name(b).upper()} - {buyers.text(b)}\n"
                f"    YOUR SHARES: {functions.get_shares(b)}%   SHARE PRICE: {functions.price_to_str(functions.get_share_price(b))} PER 1%\n")
    out += "\nTHE MORE SHARES YOU OWN, THE MORE A FIRM DEPENDS ON YOU. WHAT YOU DO NOT OWN, GROWS ON ITS OWN.\n"
    mine = functions.get_player_firms()
    out += "YOUR FIRMS NOW: " + ", ".join(f"{buyers.name(f).upper()} {functions.get_shares(f)}%" for f in mine) + "\n"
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
