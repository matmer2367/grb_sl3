from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import functions
from gamedata import buyers

offers = []   # firm ids Skell wants to buy from the player (set by the report)
next_id = "RMU_MENUE"

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if not offers:
            self.next_prompt_id = functions.next_page_after_chain_page(next_id)
            return
        b = offers.pop(0)
        if result.result == "s":
            functions.accept_skell_offer(b)
        elif result.result == "d":
            functions.decline_skell_offer(b)
        functions.save_localdata_to_file()
        self.next_prompt_id = "RMU_FIRM_OFFER" if offers else next_id

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_text() -> str:
    if not offers:
        return "NO OFFER.\n"
    b = offers[0]
    n = buyers.name(b).upper()
    mine = functions.get_shares(b)
    pay = ", ".join(f"{v:.0f} {k}" for k, v in functions.get_skell_offer_value(b).items())
    return (f"SKELL OFFERS TO BUY OUT {n}.\n"
            f"  YOU HOLD {mine}% OF THE FIRM. SKELL PAYS {int(buyers.OFFER_SURCHARGE*100)}% ABOVE THE SHARE VALUE: {pay}\n"
            f"  [S] SELL: YOU GET THE MONEY, BUT YOU HELPED SKELL. THE FIRM TURNS TO THE OTHER SIDE AND YOU GET BR.\n"
            f"  [D] DECLINE: THE FIRM STAYS INDEPENDENT. SKELL WILL NOT FORGET AND MAY RAID IT, YOUR SHARES WOULD BE LOST.\n")

#mandatory
msg = [lambda: get_text()]
message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.PromptKeyOption(30, "S", "SELL TO SKELL"),
            console_prompt.PromptKeyOption(31, "D", "DECLINE"),
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("s"), userInput.CharCondition("d")]}
