import time
from Prompt import InputHandler, console_prompt, userInput
from Prompt.userInput.Result import UserInputResult
from ..bcolors import bcolors

class DefInputHandler(InputHandler):
    def handleCharInput(self, result: UserInputResult):
        if result.result == "q":
            self.next_prompt_id = "RMU_MENUE"

    def handleOptionInput(self, result: UserInputResult):
        pass
    
    def handleStringInput(self, result: UserInputResult):
        pass
    
    def on_next_prompt_id_changed(self):
        pass

#mandatory
msg = [
    lambda:
        "----------STORY---------\n"
        "SKELL-TECH is officially an organization that focuses mainly on technology and "
        "innovations. They produce drones and and many things for private use. What the population "
        "on that island is not aware of, is that they are controlled by a militia force called SKELL. "
        "Their goal is to control and to ensure a system for enslavement of the population. A high percentage "
        "of birth of the children will be taken and dismantled for laboratory usage, which is mainly the reason "
        "why the player will not find any children on that island. The population will not be informed and only told, "
        "that they will take care of their children, so that they will be trained for military purpose one day, which "
        "is also true but if their genetics are not useful then they do that dismantling of organs and so on. "
        "Many and not if all of the militia on that island is fully aware of that and they also are responsible for it. "
        "They control the people, enforce propaganda for technology and how important it is and they take children from "
        "their homes.\n"
        "The main Character played by the player is officially sent by the police department of the nearest city in USA "
        "to the island, due to reports by near tourists. The police officer is not aware that the regime of his country "
        "is deeply involved in this organization. Due to that he removes his police badge on a specific kill count ingame "
        "and establishes one on his own. When the game progress he will also establish his own team, which helps him to execute "
        "the milita force on the island. Death is the price every SKELL-Militia has to pay for their deeds. The player,  "
        "which is sent by the police department of Chicago, is secretly not a human but a death-angel in disguise, which "
        "is sent to earth by the heavenly realm for this purpose of execution. "
        "GOOD LUCK!\n"
]

message = msg[0]

ih = DefInputHandler()
pr = console_prompt.Cons_Prompt(
    "RMU-2040 DEVICE",
    prompt_message=console_prompt.PromptMessage(message()),
    prompt_key_options=[
            console_prompt.templates.PromptKeyOptionsTemplate.QUIT
    ]
)

#mandatory
initial_pr = False
pd = {"cons_prompt": pr, "input_handler": ih, "extra_conditions": []}