import os
from Prompt import prompting
import gamedata
import pages
import sys
import localdata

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
    



while True:
    # Quit if prompot id is Quit
    if current_prompt_id == "quit":
        break
    
    # Updates String Message
    if current_prompt_id in prompt_string_messages.keys():
        prompts_list[current_prompt_id].console_prompt.update_message_text(prompt_string_messages[current_prompt_id]())
    
    ph.set_current_prompt(prompts_list[current_prompt_id])
    ph.run_current_prompt()
    last_prompt_id = current_prompt_id
    current_prompt_id = ph.read_requested_next_prompt_id()
    ph.reset_requested_next_prompt_id()