from .bcolors import *
from .prompt import *

import re

def _background_of(color: str) -> str:
    '''Turns a foreground code (e.g. [92m) into the matching bright background code ([102m).'''
    return re.sub(r"\[(\d+)m", lambda m: f"[{int(m.group(1)) + 10}m", color)

class Cons_PromptDrawer:
    def __init__(self, prompt: Cons_Prompt, line_length = 60):
        self.line_length = line_length
        self.set_new_current_prompt(prompt)
    
    def set_new_current_prompt(self, prompt: Cons_Prompt):
        self.prompt = prompt
        if self.prompt.message is not None:
            self.prompt.message.linelength = self.line_length
    
    def print_header(self, text: str, spaces: int, alignment = "left", color = bcolors.WHITE):
        '''
        alignment options:
            left, right, center
        '''
        bg = _background_of(color)
        if alignment == "left":
            print(bg+bcolors.BLACK+text.ljust(spaces)+bcolors.ENDC)
        if alignment == "right":
            print(bg+bcolors.BLACK+text.rjust(spaces)+bcolors.ENDC)
        if alignment == "center":
            print(bg+bcolors.BLACK+text.rjust(spaces//2+text.__len__()//2)+"".ljust(spaces//2-text.__len__()//2)+bcolors.ENDC)
    
    def print_message(self):
        # print header
        self.print_header(self.prompt.title, self.line_length, alignment="center", color=self.prompt.color)
        
        # print message
        if self.prompt.message is not None:
            print(self.prompt.message.getMessageLinebreaked())
        
        # print options
        if self.prompt.has_options():
            self.print_header("OPTIONS", self.line_length, color=self.prompt.color)
            for i in range(len(self.prompt.options)):
                o = self.prompt.options[i]
                index_color = o.index_color if o.index_color is not None else self.prompt.color
                print(f"{index_color}{i}{bcolors.ENDC}: {o.label}")
        
        if self.prompt.has_KeyOptions():
            self.print_header(", ".join([f"[{ko.key}] {ko.label}" for ko in self.prompt.get_key_options()]), self.line_length, color=self.prompt.color)