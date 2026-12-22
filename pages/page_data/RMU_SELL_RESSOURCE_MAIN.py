from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types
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

def get_items_str():
    str = ""
    dscore = items.data
    drlen = items.R_LENGTH
    dsize = dscore.__len__() // drlen

    for i in range(dsize):
        name = dscore[i*drlen+items.C_NAME]
        if current_search_text.lower() in name.lower() or current_search_text == "":
            if get_item_cart_amount(i) > 0:
                str += f"[{i}] {name}".ljust(30, ".")+f"x{get_item_cart_amount(i)}\n"
            else:
                str += f"[{i}] {name}\n"
    return str

def get_cart_total_win_amount_str():
    d = localdata.selling_cart
    drlen = localdata.SELLING_CART_R_LENGHT
    dsize = d.__len__() // drlen

    items_t = []
    item_amounts = []
    for item in range(dsize):
        read_item_id = d[item*drlen+localdata.SELLING_CART_ITEM_ID]
        items_t.append((read_item_id, d[item*drlen+localdata.SELLING_CART_ITEM_AMOUNT]))
    
    str = ""
    for item in items_t:
        sell_scorepoints = items.data[item[0]*items.R_LENGTH+items.C_SELL_SCOREPOINTS]
        name = items.data[item[0]*items.R_LENGTH+items.C_NAME]
        for j in range(item[1]):
            str += f"[{name}]: {sell_scorepoints}\n"
    return str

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
        f"ITEMS TO SELL:\n"
        f"{get_items_str()}\n"
        "----------------------------------------------\n"
        "CART AMOUNT:\n"
        f"{get_cart_total_win_amount_str()}"
        "----------------------------------------------\n"
        "(NOTICE: SELL ALL THE ITEMS INGAME BEFORE PRESSING CONTINUE)\n"
        "TYPE IN NUMBER TO INCREASE SELLING AMOUNT:\n"
        "TYPE TEXT TO SEARCH ITEM:\n"
        "..............\n"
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