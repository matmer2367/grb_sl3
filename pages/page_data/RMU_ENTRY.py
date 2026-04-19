from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import scoretypes
import functions
import localdata
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "quit"
        if result.result == "c":
            functions.load_score()
            functions.load_unlocking_table()
            functions.unblock_unlockings()
            
            d = localdata.unlockings
            rlen = localdata.UNLOCKING_R_LENGTH
            size = d.__len__() // rlen
            for i in range(size):
                print(d[i*rlen:i*rlen+rlen])

            self.next_prompt_id = "quit"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory

message = lambda: "PRESS C TO START"

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE,
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = True
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}