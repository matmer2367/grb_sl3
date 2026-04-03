import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors

neutralized_amount = 0
points_per_neutralized = 0

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        global neutralized_amount
        if result.result >= 0:
            neutralized_amount = result.result
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR_RESULT"
            gamedata.shared.add_buffer_score(neutralized_amount*points_per_neutralized)
            gamedata.shared.save_to_file("./save_data.json")
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        "PLAYER REPORTED OUTPOST COORDINATE WILL BE SENT DIRECTLY TO CENTRAL\n"
        "------------------------------------------------------\n"
        "TYPE IN THE NUMBER OF NEUTRALIZED SOLDIERS"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 999999)]}