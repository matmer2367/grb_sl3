from .bcolors import bcolors

class PromptNumeratedOption:
    def __init__(self, label: str, index_color = bcolors.WHITE):
        self.label = label
        self.index_color = index_color

class PromptKeyOption:
    def __init__(self, id: int, key: str, label: str, color = bcolors.WHITE, key_is_typeable = True):
        self.id = id
        self.key = key
        self.label = label
        self.color = color
        self.key_is_typeable = key_is_typeable