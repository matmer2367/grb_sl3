from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
import localdata, functions
from gamedata import region

on_done = lambda: "RMU_MENUE"   # set by the caller: runs after the region is known, returns the next page id
title = "WHERE ARE YOU RIGHT NOW?"
cancellable = True   # False: the step is mandatory (finale, respawn), [r] does nothing

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        global on_done
        if result.result == "r" and cancellable:
            localdata.switch_pending = False   # a cancelled switch must not hijack the next report
            on_done = lambda: "RMU_MENUE"      # no stale callback (e.g. do_switch) for the next caller
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        if 0 <= result.result < region.data.__len__() // region.R_LENGTH:
            localdata.current_region = result.result
            functions.save_localdata_to_file()
            self.next_prompt_id = on_done()

    def handleStringInput(self, result: UserInputResult):
        pass

    def on_next_prompt_id_changed(self):
        pass

def get_regions_list():
    s = ""
    for n, r in enumerate(functions.data_iterate_set(region.data, region.R_LENGTH)):
        s += f"[{n}] {r[region.C_NAME].upper()}\n"
    return s

#mandatory
msg = [
    lambda:
        f"{title}\nSELECT THE REGION YOUR CHARACTER IS IN:\n"
        "----------------------------------\n"
        f"{get_regions_list()}"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "GBR SL3 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.RETURN,
            console_prompt.templates.PromptKeyOptionsTemplate.SELECT_DIGIT,
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": [userInput.NumberCondition(0, 99999)]}
