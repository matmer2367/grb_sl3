from typing import List

from .message import *
from .options import *
from .templates import *
from .bcolors import bcolors

class Cons_Prompt:
    def __init__(self, title: str, prompt_message: PromptMessage = None, prompt_options: List[PromptNumeratedOption] = [], prompt_key_options: List[PromptKeyOption] = [], color = bcolors.WHITE):
        self.title = title
        self.color = color
        self.message = prompt_message
        self.options = prompt_options
        self.key_options = prompt_key_options
    
    def update_message_text(self, text: str):
        self.message.message = text
    
    def has_options(self):
        return self.options.__len__() > 0
    
    def get_key_options(self) -> list:
        if self.has_options():
            return [PromptKeyOptionsTemplate.SELECT_OPTION]+self.key_options
        else:
            return self.key_options
    
    def has_KeyOptions(self):
        return self.get_key_options().__len__() > 0