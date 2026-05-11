import random
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors
import localdata, functions
from gamedata import items, unlocking_types, weapon_states, weapon_types, weapons

current_search_text = ""

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"
        if result.result == "c":
            add_weapons_to_storage()
            localdata.weapons_confiscation_cart.clear()
            self.next_prompt_id = "RMU_MENUE"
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

def get_weapons_str():
    str = ""
    weapons_list = functions.data_select_columns(weapons.data, weapons.R_LENGTH, weapons.C_WEAPON_TYPE, weapons.C_NAME)
    count = 0
    for w in functions.data_iterate_set(weapons_list, 2):
        weapon_type_name = weapon_types.data[w[0]*weapon_types.R_LENGTH+weapon_types.C_NAME]
        weapon_name = w[1]
        weapon_cart_index = functions.data_find(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH, localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX, count)
        if current_search_text.lower() in weapon_name.lower() or current_search_text == "":
            if weapon_cart_index == -1:
                str += f"[{count}] ({weapon_type_name.upper()}): {weapon_name}\n"
            else:
                str += f"[{count}] ({weapon_type_name.upper()}): {weapon_name}".ljust(50, ".")+f"x{localdata.weapons_confiscation_cart[weapon_cart_index+localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]}\n"

        count += 1
    return str

def get_cart_str():
    str = "CURRENT CART:\n"
    for v in functions.data_iterate_set(localdata.weapons_confiscation_cart, localdata.WEAPONS_CONFISCATION_CART_R_LENGTH):
        num = v[localdata.WEAPONS_CONFISCATION_CART_C_AMOUNT]
        weapon_name = weapons.data[v[localdata.WEAPONS_CONFISCATION_CART_C_WEAPON_INDEX]*weapons.R_LENGTH+weapons.C_NAME]
        str += f"{num}x {weapon_name}\n"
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
        "(NOTICE: SELL ALL THE ITEMS INGAME BEFORE PRESSING CONTINUE)\n"
        "TYPE IN NUMBER TO INCREASE CONFISCATING AMOUNT:\n"
        "TYPE TEXT TO SEARCH WEAPON:\n"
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