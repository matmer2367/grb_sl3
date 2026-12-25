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

#mandatory
msg = [
    lambda:
        "!!! FILES CLOSED !!!\n"
        "......\n"
        "There is no one left who carries this name.\n"
        "Your files are closed.\n"
        f"{'The squads that followed the operative are gone as well.' + chr(10) if stats['squads'] else ''}"
        f"{rebel_line()}"
        "......\n"
        "---REPORT-------------------------------------------\n"
        f"ROUNDS PLAYED: {stats['rounds']}\n"
        f"TIMES CAPTURED: {stats['captures']}\n"
        f"{'REBEL STORY ACT REACHED: ' + str(stats['rebel_act']) + '/3' + chr(10) if stats['rebel'] else ''}"
        "......\n"
        "What happens on the island is not part of these files.\n"
        "A new person begins.\n"
        "PRESS CONTINUE"
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
