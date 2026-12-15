import pkgutil

initial_page_id = ""
console_prompts = {}
string_messages = {}

for _, module_name, is_pkg in pkgutil.iter_modules(["./pages/page_data"]):
    if module_name == "TEMPLATE":
        continue
    module = __import__(f"pages.page_data.{module_name}", fromlist=(module_name))
    string_messages.update({module_name: module.message})
    console_prompts[module_name] = module.pd
    if module.initial_pr:
        initial_page_id = module_name