import timer
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from gamedata import gamedata
from ..bcolors import bcolors
from . import REPORT_OUTPOST_CLEAR

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if result.result == 0:
            self.next_prompt_id = "NARRATIVE_DEAD"
            gamedata.shared.recreate_new_score_table()
            gamedata.shared.score_mechanism.killscore_controller.kc_manager.reset()
            gamedata.shared.score_mechanism.score_controller.reset()
            gamedata.shared.reset_buffer_score()
            gamedata.shared.kill_amount_pivot_is_set = False
            gamedata.shared.marked_as_dead = False
            gamedata.shared.task_manager.reset_level()
            gamedata.shared.task_manager.reset_task_list()
            gamedata.shared.task_manager.generate_tasks()
            gamedata.shared.update_next_unlocking_changes()
            gamedata.shared.save_to_file("./save_data.json")
        if result.result == 1:
            gamedata.shared.set_mark_as_dead(True)
            self.next_prompt_id = "RMU_MENUE"
        if result.result == 2 or result.result == 3:
            self.next_prompt_id = "REPORT_SOLDIER"
        if result.result == 4:
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR"
            REPORT_OUTPOST_CLEAR.points_per_neutralized = 20    
        if result.result == 5:
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR"
            REPORT_OUTPOST_CLEAR.points_per_neutralized = 140
        if result.result == 6:
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR"
            REPORT_OUTPOST_CLEAR.points_per_neutralized = 320
        if result.result == 7:
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR"
            REPORT_OUTPOST_CLEAR.points_per_neutralized = 570
        if result.result == 8:
            self.next_prompt_id = "REPORT_OUTPOST_CLEAR"
            REPORT_OUTPOST_CLEAR.points_per_neutralized = 870
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "------------------------------------------------------\n"
        "HEADQUARTER REPORT SCREEN\n"
        "------------------------------------------------------"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_options=[
            console_prompt.PromptNumeratedOption("[THE CURRENT OPERATOR IS DEAD]"),
            console_prompt.PromptNumeratedOption("[MARK OPERATOR AS DEAD]"),
            console_prompt.PromptNumeratedOption("[PATROULING SOLDIERS]"),
            console_prompt.PromptNumeratedOption("[STATIONED SOLDIERS]"),
            console_prompt.PromptNumeratedOption("[CLEARED SAM-BASE]"),
            console_prompt.PromptNumeratedOption("[CLEARED CHECKPOINT]"),
            console_prompt.PromptNumeratedOption("[CLEARED BASE]"),
            console_prompt.PromptNumeratedOption("[CLEARED WOLVES BASE]"),
            console_prompt.PromptNumeratedOption("[CLEARED BASE UNDER GAS]")
    ],
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}