import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons
from utils import weapon_list

current_search_text = ""

class DefInputHandler(InputHandler):
    takes_empty_input = True   # empty Enter clears the search
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "c":
            from . import RMU_CONFISCATION_RESULT
            RMU_CONFISCATION_RESULT.confiscated = credit_cart_points()
            add_weapons_to_storage()
            localdata.weapons_confiscation_cart.clear()
            self.next_prompt_id = "RMU_CONFISCATION_RESULT"
        if result.result == "e":
            self.next_prompt_id = "RMU_CONFISCATE_REGISTERED"
        if result.result == "r":
            localdata.weapons_confiscation_cart.clear()
            self.next_prompt_id = "RMU_CONFISCATION_OVERVIEW"
        

    def handleOptionInput(self, result: UserInputResult):
        confiscation_weapon_id = result.result
        if (weapons.data.__len__() // weapons.R_LENGTH) > confiscation_weapon_id >= 0:
            found_i = functions.data_find(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH, localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX, confiscation_weapon_id)
            if found_i == -1:
                localdata.weapons_confiscation_cart.append(confiscation_weapon_id)
                localdata.weapons_confiscation_cart.append(1)
            else:
                localdata.weapons_confiscation_cart[found_i+localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT] += 1
        
        self.next_prompt_id = "RMU_CONFISCATION_OVERVIEW"
    
    def handleStringInput(self, result: UserInputResult):
        global current_search_text
        current_search_text = result.result
        self.next_prompt_id = "RMU_CONFISCATION_OVERVIEW"
    
    def on_next_prompt_id_changed(self):
        pass

def add_weapons_to_storage():
    for wc in functions.data_iterate_set(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH):
        weapon_id = wc[localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX]
        for i in range(wc[localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]):
            localdata.weapons_storage.append(weapon_id)
            if random.random() >= 0.7:
                localdata.weapons_storage.append(weapon_states.BROKEN)
            else:
                localdata.weapons_storage.append(weapon_states.DIRTY)
            localdata.weapons_storage.append(0)
            localdata.weapons_storage.append(0)
            localdata.weapons_storage.append(0)

def credit_cart_points() -> list:
    '''Credits the points of every cart line; returns [(name, amount, code, points per weapon)].'''
    out = []
    for wc in functions.data_iterate_set(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH):
        wid = wc[localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX]
        num = wc[localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]
        code, pts = functions.credit_confiscation_points(wid, num)
        out.append((weapon_list.get_name(wid), num, code, pts))
    return out

def get_weapons_str():
    str_out = ""
    # wp_id is the index in weapons.data, the selection in handleOptionInput relies on it
    for wp_id in range(weapons.data.__len__() // weapons.R_LENGTH):
        if not weapon_list.matches_search(wp_id, current_search_text):
            continue
        line = f"[{wp_id:>2}] {weapon_list.get_type_name(wp_id):<4} {weapon_list.get_name(wp_id):<24}"
        weapon_cart_index = functions.data_find(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH, localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX, wp_id)
        if weapon_cart_index == -1:
            str_out += line + "\n"
        else:
            str_out += line.ljust(50, ".")+f"x{localdata.weapons_confiscation_cart[weapon_cart_index+localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]}\n"
    if str_out == "":
        str_out = "NO WEAPON MATCHES THE SEARCH\n"
    return str_out

def get_cart_str():
    str = "CURRENT CART:\n"
    for v in functions.data_iterate_set(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH):
        num = v[localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]
        weapon_name = weapons.data[v[localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX]*weapons.R_LENGTH+weapons.C_NAME]
        wid = v[localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX]
        str += f"{num}x {weapon_name} (+{functions.get_confiscation_points(wid)*num} {'BR' if functions.confiscation_is_evil() else 'LB'})\n"
    return str

#mandatory
msg = [
    lambda:
        f"ITEMS TO CONFISCATE:\n"
        "----------------------------------------------\n"
        "WEAPONS:\n"
        f"{get_weapons_str()}"
        "----------------------------------------------\n"
        f"{get_cart_str()}"
        "----------------------------------------------\n"
        f"{bcolors.YELLOW}(NOTICE: SELL ALL THE ITEMS INGAME BEFORE PRESSING CONTINUE){bcolors.ENDC}\n"
        "TYPE IN NUMBER TO INCREASE CONFISCATING AMOUNT:\n"
        "TYPE TEXT TO SEARCH WEAPON (NAME OR TYPE):\n"
        f"{weapon_list.search_field_str(current_search_text)}\n"
        "(EMPTY TEXT CLEARS THE SEARCH)\n"
        "TYPE R TO RESET CART\n"
        "TYPE E TO CONFISCATE A REGISTERED WEAPON YOU ARE CARRYING\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT,
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.RESET,
            console_prompt.PromptKeyOption(20, "E", "CONFISCATE REGISTERED"),
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
            console_prompt.templates.PromptKeyOptionsTemplate.TYPE_TEXT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999), userInput.CharCondition("e"), userInput.StringCondition()]}