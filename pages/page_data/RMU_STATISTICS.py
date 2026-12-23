from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from utils import text_list, item_statistics

ROUNDS_SHOWN = 15  # newest rounds in the per-round table

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def build_statistics_text() -> str:
    records = item_statistics.read_records()
    if len(records) == 0:
        return "NO ITEM STATISTICS YET (items are counted when you confirm a sale)"

    # totals per item
    totals = {}
    for r in records:
        entry = totals.setdefault(r["item"], {"amount": 0, "first": r["ts"], "last": r["ts"]})
        entry["amount"] += r["amount"]
        entry["last"] = max(entry["last"], r["ts"])
        entry["first"] = min(entry["first"], r["ts"])
    item_rows = [
        [name, str(v["amount"]), v["first"][:10], v["last"][:10]]
        for name, v in sorted(totals.items(), key=lambda kv: kv[1]["amount"], reverse=True)
    ]
    text = text_list.format_table(["ITEM", "AMOUNT", "FIRST", "LAST"], item_rows, [34, 8, 12, 12], title="ITEMS SOLD (ALL TIME)")

    # per round
    per_round = {}
    for r in records:
        per_round[r["round"]] = per_round.get(r["round"], 0) + r["amount"]
    round_rows = [[str(rnd), str(per_round[rnd])] for rnd in sorted(per_round)[-ROUNDS_SHOWN:]]
    text += "\n\n" + text_list.format_table(["ROUND", "ITEMS SOLD"], round_rows, [10, 12], title=f"PER ROUND (last {ROUNDS_SHOWN})")

    # per day
    per_day = {}
    for r in records:
        day = r["ts"][:10]
        per_day[day] = per_day.get(day, 0) + r["amount"]
    day_rows = [[day, str(per_day[day])] for day in sorted(per_day)]
    text += "\n\n" + text_list.format_table(["DAY", "ITEMS SOLD"], day_rows, [12, 12], title="PER DAY")
    return text

#mandatory
msg = [
    lambda: build_statistics_text()
    ]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}
