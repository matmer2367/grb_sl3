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
    # firms that exist since report 0 were there before the player: their owners hand over the shares. Later ones are really founded.
    given = [b for b in firms if buyers.FOUNDING_ROUND.get(b, 1) == 0]
    founded = [b for b in firms if b not in given]
    out = ""
    for head, group in (("THEY GAVE YOU THEIR SHARES:", given), ("NEW FIRM FOUNDED BY YOU:", founded)):
        if not group:
            continue
        if out:
            out += "\n"
        out += head + "\n"
        for b in group:
            out += (f"  {buyers.name(b).upper()} - {buyers.text(b)}\n"
                    f"    YOUR SHARES: {functions.get_shares(b)}%   SHARE PRICE: {functions.price_to_str(functions.get_share_price(b))} PER 1%\n")
    if founded:
        out += (f"\nYOU KEPT ONLY {buyers.FOUNDER_SHARE}% ON PURPOSE. THE FOUNDING WAS IMPORTANT TO YOU, BUT YOU WANT THE FIRM\n"
                "TO RUN ON ITS OWN WITHOUT YOU. THE REST BELONGS TO THE PEOPLE WHO WORK THERE.\n")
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
