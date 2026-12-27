from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

# Personal closing report: shown when the last person is dead. It says nothing about the fate of the island.
next_id = "REGISTER_KILLS_PIVOT"
stats = {"rounds": 0, "captures": 0, "rebel": False, "rebel_act": 0, "squads": False}

def rebel_line() -> str:
    if not stats["rebel"]:
        return ""
    lines = {
        0: "The civilian was never hunted. He simply disappeared.\n",
        1: "The civilian was hunted by Skell Tech, and he did not escape twice.\n",
        2: "The civilian had found a cell of the resistance. It lost him.\n",
        3: "The civilian took a depot from Skell Tech once and founded a squad. It carries on without him.\n",
    }
    return lines.get(stats["rebel_act"], "")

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

RANKS = [(0, "GHOST"), (10, "ROOKIE"), (25, "SURVIVOR"), (50, "VETERAN"), (100, "LEGEND")]

def rank() -> str:
    r = stats["rounds"]
    return [name for need, name in RANKS if r >= need][-1]

def bar(value: int, maximum: int, width: int = 20) -> str:
    filled = min(width, round(width * value / maximum)) if maximum else 0
    return "[" + "#" * filled + "." * (width - filled) + "]"

def report_text() -> str:
    rows = [
        f"  RANK ............ {rank()}",
        f"  ROUNDS PLAYED ... {stats['rounds']}",
        f"  CAPTURED ........ {stats['captures']}x",
    ]
    if stats["captures"]:
        rows.append(
            "    Skell Tech caught you while no squad knew you yet.\n"
            "    You survived as a prisoner, but each capture brings\n"
            "    the real death closer. The third one is final."
        )
    if stats["rebel"]:
        rows.append(f"  REBEL STORY ..... ACT {stats['rebel_act']}/3 {bar(stats['rebel_act'], 3, 12)}")
    if stats["squads"]:
        rows.append("  SQUADS .......... LOST WITH YOU")
    return "\n".join(rows) + "\n"

#mandatory
msg = [
    lambda:
        "=========================================\n"
        "          !!! FILES CLOSED !!!\n"
        "=========================================\n"
        "There is no one left who carries this name.\n"
        "Your files are closed.\n"
        f"{'The squads that followed the operative are gone as well.' + chr(10) if stats['squads'] else ''}"
        f"{rebel_line()}"
        "\n"
        "---------------- REPORT -----------------\n"
        f"{report_text()}"
        "-----------------------------------------\n"
        "\n"
        "What happens on the island is not part of these files.\n"
        "A new person begins.\n"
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
