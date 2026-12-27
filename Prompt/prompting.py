from .userInput import *
from .flag_handling import *
from .console_prompt import *

import os

class InputHandler:
    takes_empty_input = False   # True on pages with a search field: an empty Enter clears the search

    def __init__(self):
        self.next_prompt_id = -1

    def handleCharInput(self, result: UserInputResult):
        pass

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

class Prompt:
    def __init__(self, id: int, console_prompt: Cons_Prompt, input_handler: InputHandler, extra_conditions: List[Condition.InputCondition] = None):
        if extra_conditions is None:
            extra_conditions = []
        self.id = id
        self.console_prompt = console_prompt
        self.input_handler = input_handler
        self.extra_conditions = extra_conditions
    
    def createDrawer(self, line_length: int = 80):
        return Cons_PromptDrawer(self.console_prompt, line_length)
    
    def recieve_input_conditions(self):
        result: List[Condition.InputCondition] = []
        
        # When Prompt has defined Key Options as labels
        for ko in self.console_prompt.key_options:
            if ko.key_is_typeable:
                result.append(Condition.CharCondition(ko.key))
        
        # When Options list has options
        result.append(Condition.NumberCondition(0, self.console_prompt.options.__len__()-1))
        result.extend(self.extra_conditions)
        
        return result

class PromptHandler:
    def __init__(self, initial_prompt: Prompt = None):
        self.currentPrompt = None
        self.current_drawer = None
        self.current_input_conditions = None
        self.set_current_prompt(initial_prompt) if initial_prompt is not None else None
        self.debug_mode = False
        self.refresh_callback = None   # called to rebuild the page text (e.g. on empty Enter)

    def set_current_prompt(self, new_prompt: Prompt, line_length: int = 100):
        self.currentPrompt = new_prompt
        self.current_drawer = self.currentPrompt.createDrawer(line_length)
        self.current_input_conditions = self.currentPrompt.recieve_input_conditions()

    def routeInputHandling(self, result: UserInputResult, input_handler: InputHandler):
        if check_flag(result.flags, ResultFlags.IS_SINGULAR_CHAR):
            input_handler.handleCharInput(result)
        if check_flag(result.flags, ResultFlags.IS_INT):
            input_handler.handleOptionInput(result)
        if check_flag(result.flags, ResultFlags.IS_STRING) and not check_flag(result.flags, ResultFlags.IS_SINGULAR_CHAR):
            input_handler.handleStringInput(result)

    def read_requested_next_prompt_id(self):
        return self.currentPrompt.input_handler.next_prompt_id

    def reset_requested_next_prompt_id(self):
        self.currentPrompt.input_handler.next_prompt_id = -1

    def run_current_prompt(self):
        while True:
            if not self.debug_mode:
                os.system("cls")
            self.current_drawer.print_message()
            userInputResult = recieve_user_input(self.current_input_conditions)
            empty_wanted = userInputResult.result == "" and not check_flag(userInputResult.flags, ResultFlags.INVALID) \
                and getattr(self.currentPrompt.input_handler, "takes_empty_input", False)
            if (check_flag(userInputResult.flags, ResultFlags.INVALID) or userInputResult.result == "") and self.refresh_callback is not None and not empty_wanted:
                self.refresh_callback()
                continue
            self.routeInputHandling(userInputResult, self.currentPrompt.input_handler)
            if self.read_requested_next_prompt_id() != -1:
                self.currentPrompt.input_handler.on_next_prompt_id_changed()
                break