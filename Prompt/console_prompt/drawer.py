from .bcolors import *
from .prompt import *

class Cons_PromptDrawer:
    def __init__(self, prompt: Cons_Prompt, line_length = 60):
        self.line_length = line_length
        self.set_new_current_prompt(prompt)
    
    def set_new_current_prompt(self, prompt: Cons_Prompt):
        self.prompt = prompt
        if self.prompt.message is not None:
            self.prompt.message.linelength = self.line_length
    
    def print_header(self, text: str, spaces: int, alignment = "left"):
        '''
        alignment options:
            left, right, center
        '''
        if alignment == "left":
            print(bcolors.WHITEBACKGROUND+bcolors.BLACK+text.ljust(spaces)+bcolors.ENDC)
        if alignment == "right":
            print(bcolors.WHITEBACKGROUND+bcolors.BLACK+text.rjust(spaces)+bcolors.ENDC)
        if alignment == "center":
            print(bcolors.WHITEBACKGROUND+bcolors.BLACK+text.rjust(spaces//2+text.__len__()//2)+"".ljust(spaces//2-text.__len__()//2)+bcolors.ENDC)
    
    def print_message(self):
        # print header
        self.print_header(self.prompt.title, self.line_length, alignment="center")
        
        # print message
        if self.prompt.message is not None:
            print(self.prompt.message.getMessageLinebreaked())
        
        # print options
        if self.prompt.has_options():
            self.print_header("OPTIONS", self.line_length)
            for i in range(len(self.prompt.options)):
                o = self.prompt.options[i]
                print(f"{o.index_color}{i}{bcolors.ENDC}: {o.label}")
        
        if self.prompt.has_KeyOptions():
            self.print_header(", ".join([f"[{ko.key}] {ko.label}" for ko in self.prompt.get_key_options()]), self.line_length)