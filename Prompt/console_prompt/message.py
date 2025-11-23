class PromptMessage:
    def __init__(self, message: str, linelength = 60):
        self.message = message
        self.linelength = linelength
        
    def set_message(self, new_message: str):
        self.message = new_message
    
    def _break_lines(self, text: str, linelength: int):
        words = text.split(" ")
        char_counter = 0
        result_string = ""
        for w in words:
            if char_counter+w.__len__() >= linelength:
                char_counter = 0
                result_string += "\n"
            
            result_string += w
            char_counter += w.__len__()
            result_string += " "
            char_counter += 1
        
        return result_string
    
    def getMessageLinebreaked(self):
        lines = self.message.split("\n")
        
        result_lines = [self._break_lines(l, self.linelength) for l in lines]
        
        return "\n".join(result_lines)