import json
import os
from datetime import datetime
from gamedata import items
from utils.paths import app_dir

# One JSON line per sold item. Kept separate from save_data.yml so it survives save resets.
STATS_FILE = os.path.join(app_dir(), "item_statistics.jsonl")

def log_sold_items(cart: list, cart_r_len: int, round_number: int) -> bool:
    '''
    Appends one line per sold item (ts, round, item_id, item, amount) to the statistics file.
    Called right before the sell cart is cleared. Never raises, so a failing log cannot break the game.
    '''
    try:
        ts = datetime.now().isoformat(timespec="seconds")
        with open(STATS_FILE, "a", encoding="utf-8") as f:
            for i in range(cart.__len__() // cart_r_len):
                item_id = cart[i*cart_r_len]
                amount = cart[i*cart_r_len+1]
                name = items.data[item_id*items.R_LENGTH+items.C_NAME]
                record = {"ts": ts, "round": round_number, "item_id": item_id, "item": name, "amount": amount}
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        return True
    except Exception as e:
        print(f"WARNING: could not write item statistics ({e})")
        return False

def read_records() -> list:
    '''Returns all logged records. Broken lines are skipped.'''
    records = []
    if not os.path.exists(STATS_FILE):
        return records
    with open(STATS_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            try:
                records.append(json.loads(line))
            except ValueError:
                continue
    return records
