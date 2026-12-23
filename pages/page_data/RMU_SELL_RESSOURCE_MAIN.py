from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, item_types, unlocking_types
from utils import item_statistics
from pages.page_data import RMU_SELL_SUMMARY

current_search_text = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "r":
            reset_sell_card()
            self.next_prompt_id = "RMU_SELL_RESSOURCE_MAIN"
        if result.result == "c":
            # the sold items belong to the round that is being reported next (round_number + 1)
            item_statistics.log_sold_items(localdata.selling_cart, localdata.SELLING_CART_R_LENGHT, localdata.round_number + 1)
            functions.add_sell_values_to_score_surpluses()
            RMU_SELL_SUMMARY.sold_items = get_sold_items_for_summary()
            reset_sell_card()
            self.next_prompt_id = "REGISTER_KILLS_CURRENT"

    def handleOptionInput(self, result: UserInputResult):
        add_to_sell_item(result.result)
        self.next_prompt_id = "RMU_SELL_RESSOURCE_MAIN"

    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_SELL_RESSOURCE_MAIN"

    def on_next_prompt_id_changed(self):
        pass

def get_item_cart_amount(item_id: int) -> int:
    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    dsize = d.__len__() // drlen

    item_cart_amount = 0
    for i in range(dsize):
        read_item_id = d[i*drlen+localdata.SELLING_CART_ITEM_ID]
        if read_item_id == item_id:
            item_cart_amount = d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT]

    return item_cart_amount

def item_matches_search(item_id: int) -> bool:
    if current_search_text == "":
        return True
    needle = current_search_text.lower()
    name = items.data[item_id*items.R_LENGTH+items.C_NAME]
    type_name = item_types.data[items.data[item_id*items.R_LENGTH+items.C_TYPE]]
    return needle in name.lower() or needle in type_name.lower()

def get_permitted_buy_ids() -> set:
    # rows of the unlockings table are localdata.UNLOCKINGS_R_LENGTH wide (type, slot, value, order)
    permitted = functions.get_unlockings_filter(unlocking_types.ITEM_BUY_PERMISSION)
    return {
        permitted[i+localdata.UNLOCKINGS_C_SLOT_ID]
        for i in functions.data_iterate_index(permitted, localdata.UNLOCKINGS_R_LENGTH)
        if permitted[i+localdata.UNLOCKINGS_C_VALUE_ID]
    }

def get_items_str():
    str_out = ""
    permitted_ids = get_permitted_buy_ids()
    dsize = items.data.__len__() // items.R_LENGTH

    for i in range(dsize):
        if not item_matches_search(i):
            continue
        name = items.data[i*items.R_LENGTH+items.C_NAME]
        type_name = item_types.data[items.data[i*items.R_LENGTH+items.C_TYPE]].upper()
        cart_amount = get_item_cart_amount(i)

        # i is the item id, the selection in add_to_sell_item relies on it
        line = f"[{i:>2}] {type_name:<9} {name:<21}"
        if cart_amount > 0:
            line = line.ljust(44, ".") + f"x{cart_amount}"
        if i in permitted_ids:
            line = f"{bcolors.GREEN}{line}{bcolors.ENDC}"
        str_out += line + "\n"
    if str_out == "":
        str_out = "NO ITEM MATCHES THE SEARCH\n"
    return str_out

def get_cart_total_win_amount_str():
    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    dsize = d.__len__() // drlen

    items_t = []
    item_amounts = []
    for item in range(dsize):
        read_item_id = d[item*drlen+localdata.SELLING_CART_ITEM_ID]
        items_t.append((read_item_id, d[item*drlen+localdata.SELLING_CART_ITEM_AMOUNT]))

    str_out = ""
    for item in items_t:
        sell_scorepoints = items.data[item[0]*items.R_LENGTH+items.C_SELL_SCOREPOINTS]
        name = items.data[item[0]*items.R_LENGTH+items.C_NAME]
        for j in range(item[1]):
            str_out += f"[{name}]: {sell_scorepoints}\n"
    return str_out

def item_is_permitted_to_buy(item_id: int) -> bool:
    # rows of the unlockings table are localdata.UNLOCKINGS_R_LENGTH wide (type, slot, value, order),
    # NOT unlocking_types.R_LENGTH. Using the wrong stride made the order number of a row (e.g. 19)
    # match as a slot id, which blocked the item with that id (Integrated Chipset = 19).
    permitted_buyables = functions.get_unlockings_filter(unlocking_types.ITEM_BUY_PERMISSION)
    for i in functions.data_iterate_index(permitted_buyables, localdata.UNLOCKINGS_R_LENGTH):
        if permitted_buyables[i+localdata.UNLOCKINGS_C_SLOT_ID] == item_id:
            return bool(permitted_buyables[i+localdata.UNLOCKINGS_C_VALUE_ID])
    return False

def add_to_sell_item(item_id: int):
    if item_is_permitted_to_buy(item_id):
        return

    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    dsize = d.__len__() // drlen

    item_in_cart_already = False
    found_item_index = 0
    for i in range(dsize):
        if item_id == d[i*drlen+localdata.SELLING_CART_ITEM_ID]:
            item_in_cart_already = True
            found_item_index = i*drlen

    if item_in_cart_already:
        d[found_item_index+localdata.SELLING_CART_ITEM_AMOUNT] += 1
    elif item_id < items.data.__len__()//items.R_LENGTH:
        d.append(item_id)
        d.append(1)

def get_sold_items_for_summary() -> list:
    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    return [
        (items.data[d[i*drlen+localdata.SELLING_CART_ITEM_ID]*items.R_LENGTH+items.C_NAME], d[i*drlen+localdata.SELLING_CART_ITEM_AMOUNT])
        for i in range(d.__len__() // drlen)
    ]

def reset_sell_card():
    localdata.selling_cart.clear()

#mandatory
msg = [
    lambda:
        f"ITEMS TO SELL:  [ID] TYPE      NAME                  CART\n"
        f"{bcolors.GREEN}GREEN{bcolors.ENDC} = PERMITTED (CANNOT BE SOLD)\n"
        "----------------------------------------------\n"
        f"{get_items_str()}"
        "----------------------------------------------\n"
        "CART AMOUNT:\n"
        f"{get_cart_total_win_amount_str()}"
        "----------------------------------------------\n"
        f"{bcolors.YELLOW}(NOTICE: SELL ALL THE ITEMS INGAME BEFORE PRESSING CONTINUE){bcolors.ENDC}\n"
        "TYPE IN NUMBER TO INCREASE SELLING AMOUNT:\n"
        "TYPE TEXT TO SEARCH ITEM (NAME OR TYPE):\n"
        f"{current_search_text if current_search_text != '' else '..............'}\n"
        "(EMPTY TEXT CLEARS THE SEARCH)\n"
        "TYPE R TO RESET CART\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.RESET,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.StringCondition()]}
