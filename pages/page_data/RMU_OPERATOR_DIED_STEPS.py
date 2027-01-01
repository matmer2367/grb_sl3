from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult

next_id = "REGISTER_KILLS_PIVOT"   # set by RMU_OPERATOR_DIED_MAIN

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "c":
            from pages.page_data import RMU_OPERATOR_DIED_MAIN
            RMU_OPERATOR_DIED_MAIN.next_backstory()
            self.next_prompt_id = next_id

    def handleOptionInput(self, result: UserInputResult):
        pass

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_str() -> str:
    from pages.page_data import RMU_OPERATOR_DIED_MAIN
    return RMU_OPERATOR_DIED_MAIN.backstory_text() + RMU_OPERATOR_DIED_MAIN.steps_text() + ".................\nPRESS CONTINUE"

msg = [lambda: get_str()]
message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage("STEPS"),
    prompt_key_options=[console_prompt.templates.PromptKeyOptionsTemplate.CONTINUE]
)

initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.CharCondition("c")]}
