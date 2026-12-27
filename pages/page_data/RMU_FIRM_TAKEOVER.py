from Prompt import InputHandler, console_prompt
from Prompt.userInput.Result import UserInputResult
import functions
from gamedata import buyers

events = []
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
    out = ""
    header = False
    for b, kind in sorted(events, key=lambda e: e[1] != "bankrupt"):
        if kind != "bankrupt" and not header:
            out += ("\n" if out else "") + "SKELL MOVED AGAINST A FIRM THAT WORKED AGAINST ITS INTERESTS:\n"
            header = True
        n = buyers.name(b).upper()
        mine = functions.get_shares(b)
        if kind == "raid" and b >= buyers.NEWGEN_FIRST and not buyers.is_offshore(b):
            out += f"  {n} WAS A COVERT FIRM. IT WAS EXPOSED AND RAIDED. NOTHING IS LEFT OF IT, ALSO NOT OF YOUR SHARES.\n"
        elif kind == "raid":
            out += f"  {n} WAS RAIDED AND IS GONE. NOTHING IS LEFT OF IT, ALSO NOT OF YOUR SHARES.\n"
        elif kind == "bankrupt":
            out += f"  {n} WENT BANKRUPT. YOUR SHARES ARE WORTHLESS. A NEW FIRM WILL FILL THE GAP SOON.\n"
        elif kind == "absorbed":
            out += f"  {n} WAS DRAINED BY SKELL OVER THE LAST REPORTS AND IS GONE. YOUR SHARES ARE WORTHLESS.\n"
        else:
            out += (f"  {n} WAS BOUGHT BY SKELL AND NOW WORKS FOR THE OTHER SIDE. SKELL WILL DRAIN IT OVER THE NEXT REPORTS. SELLING TO IT COSTS BR INSTEAD OF EARNING LB.\n"
                    f"    YOU KEEP YOUR SHARES: {mine}%\n")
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
