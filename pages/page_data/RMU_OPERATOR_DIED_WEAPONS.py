from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import weapons
import functions, localdata

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            localdata.weapons_instruction_pending = False
            after = "RMU_SQUAD_SELECT" if (localdata.squad_phase and localdata.current_squad_id == -1) else "RMU_MENUE"
            # the weapons in use must be registered too: ask for them next
            from pages.page_data import RMU_LOADOUT
            self.next_prompt_id = RMU_LOADOUT.start(after)

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def _kept_hdg_name() -> str:
    # there is always at least one allowed handgun, so this is always a valid id
    wid = functions.get_cheapest_usable_hdg_weapon_id()
    if wid < 0:
        return "HANDGUN"  # programming error fallback only
    return weapons.data[wid*weapons.R_LENGTH+weapons.C_NAME].upper()

def _attachments_text() -> str:
    return "".join(f"   - {line}\n" for line in functions.get_weapon_attachment_lines(functions.get_cheapest_usable_hdg_weapon_id()))

#mandatory
msg = [
    lambda:
        ".................\n"
        "WEAPON CLEANUP\n"
        ".................\n"
        "1. Open your inventory and sell ALL rifles/weapons,\n"
        f"   until only the [{_kept_hdg_name()}] is left.\n"
        "2. Sell ALL other handguns in the in-game shop.\n"
        f"3. Equip these standard attachments on the [{_kept_hdg_name()}]:\n"
        f"{_attachments_text()}"
        "4. Next you register the equipped weapon and its attachments\n"
        f"   in [REGISTER WEAPONS IN USE] (Rule {functions.rule_number(10)}).\n"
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
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
