import os
from Prompt import prompting
import gamedata
import pages
import sys
import localdata
import functions
from utils import text_list

last_prompt_id = -1
current_prompt_id = ""

# 1. First set the new Prompt ID and Name it in this List of Constants
prompt_ids = [
    "quit"
]
prompt_ids.extend(pages.console_prompts.keys())

prompt_string_messages = pages.string_messages

prompts_list = {k: prompting.Prompt(k, v["cons_prompt"], v["input_handler"], v["extra_conditions"]) for k, v in pages.console_prompts.items()}

ph = prompting.PromptHandler()
# FIRST PROMPT WINDOW IS DEFINED HERE
current_prompt_id = pages.initial_page_id

if sys.argv.__len__() > 1:
    argv_list = sys.argv[1:]
    if "deb" in argv_list:
        ph.debug_mode = True
    else:
        ph.debug_mode = False
    if "nload" in argv_list:
        localdata.skip_load = True
    else:
        localdata.skip_load = False
    



def autosave():
    # Never overwrite the save with a fresh state when loading was skipped
    if not localdata.skip_load:
        functions.save_localdata_to_file()

def refresh_page(pid):
    """Empty Enter: rebuild the page text and width"""
    line_length = text_list.refresh_width()
    if pid in prompt_string_messages.keys():
        prompts_list[pid].console_prompt.update_message_text(prompt_string_messages[pid]())
    ph.set_current_prompt(prompts_list[pid], line_length)

try:
    while True:
        # Quit if prompot id is Quit
        if current_prompt_id == "quit":
            break

        # adapt text and prompt width to the current console window
        line_length = text_list.refresh_width()

        # Updates String Message
        if current_prompt_id in prompt_string_messages.keys():
            prompts_list[current_prompt_id].console_prompt.update_message_text(prompt_string_messages[current_prompt_id]())

        ph.set_current_prompt(prompts_list[current_prompt_id], line_length)
        ph.refresh_callback = lambda pid=current_prompt_id: refresh_page(pid)
        ph.run_current_prompt()
        previous_prompt_id = current_prompt_id
        last_prompt_id = current_prompt_id
        current_prompt_id = ph.read_requested_next_prompt_id()
        ph.reset_requested_next_prompt_id()

        # saving happens at the important places (reports, death, switch, loadout, ...) and on exit, not on every page
except (KeyboardInterrupt, EOFError):
    print("\nInterrupted - saving...")
    if last_prompt_id != pages.initial_page_id and last_prompt_id != -1:
        autosave()

functions.flush_saves()   # the background saves must be written before the program ends
