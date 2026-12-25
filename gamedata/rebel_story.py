'''Story variants of the three rebel acts (personal level only, the fate of the island is not touched).
Placeholders: {he} {He} {his} {him} {man} for the rebel, {op_he} {op_his} {op_him} {op_man} for the squad operative.'''
import random

_MALE = {"he": "he", "He": "He", "his": "his", "him": "him", "man": "man"}
_FEMALE = {"he": "she", "He": "She", "his": "her", "him": "her", "man": "woman"}

def pronouns(gender_text: str, prefix: str = "") -> dict:
    base = _FEMALE if gender_text == "FEMALE" else _MALE
    return {prefix + k: v for k, v in base.items()}

def pick_variant(variants: list) -> list:
    return random.choice(variants)

def fill(paragraphs: list, rebel_gender: str, operative_gender: str = "MALE", squad_name: str = "") -> list:
    p = {**pronouns(rebel_gender), **pronouns(operative_gender, "op_"), "squad_name": squad_name.upper()}
    return [t.format(**p) for t in paragraphs]

HUNTED = [
    [
        "The liberated outposts did not go unnoticed. Skell Tech has a name for the deserter now,\n"
        "and it sends hunters, not soldiers: drones, trackers, a patrol that knows {his} habits.",
        "{He} hears them before {he} sees them. A night of running, of hiding in ditches and cellars.\n"
        "{He} is no operative. {He} is a civilian who has learned how the hunted survive.",
        "They find the camp {he} left an hour ago, and burn what {he} could not carry.\n"
        "But they do not find {him}. Caution kept {him} alive."
    ],
    [
        "A courier does not arrive. Then a second one. The silence tells the deserter\n"
        "that Skell Tech has started to pull the net tight around the settlements.",
        "Thermal drones sweep the hills at night. {He} lies for hours under a rusted truck,\n"
        "breathing slowly, while the light of a searcher crawls over the ground.",
        "At dawn {he} counts what is left: a torn pack, an empty canteen, a map with burned edges.\n"
        "Skell Tech took the supplies. It did not take {him}."
    ],
    [
        "There is a bounty now. The deserter reads {his} own description on a crumpled leaflet\n"
        "a frightened farmer presses into {his} hand, and then asks {him} to leave quickly.",
        "{He} leaves by the back of the barn. Behind {him}, engines. Ahead, a river\n"
        "{he} crosses chest deep, holding what matters above the water.",
        "Skell Tech tears the farm apart and finds nothing but a cold fire.\n"
        "{He} is no soldier, but a hunted {man} learns fast, and {he} is still alive."
    ],
]

NETWORK = [
    [
        "The prisoners talk. Not all of them from fear: many wait for someone to ask the right question.\n"
        "Names, safe houses, a code word spoken in a baker's shop.",
        "A small cell of locals, hidden among the settlements, has watched {him} for weeks.\n"
        "They do not trust the soldier. But they trust the civilian who frees their people.",
        "They give {him} what the resistance can spare: a drone for scouting and night vision from a stolen Skell Tech crate.\n"
        "And a lead: a Skell Tech depot that feeds half the island, guarded badly because nobody believes civilians would dare."
    ],
    [
        "One of the freed prisoners presses a folded note into {his} hand and says nothing.\n"
        "It holds a place, a time and a word: the old pump house behind the village.",
        "There is a table, a candle and six tired faces. A teacher, a mechanic, a nurse.\n"
        "They ask {him} one question: why did {he} turn {his} back on Skell Tech? {He} answers honestly.",
        "They share what they have: a drone rescued from a wreck and night vision from a stolen crate.\n"
        "And a lead: a Skell Tech depot that feeds half the island, guarded badly because nobody believes civilians would dare."
    ],
    [
        "Every outpost {he} frees leaves a trace of gratitude. Bread on a doorstep,\n"
        "a chalk mark on a wall, a child who looks away so that {he} may pass unseen.",
        "Then a woman steps out of a doorway and says {his} name, the real one.\n"
        "She leads {him} through a cellar to a room where the resistance has waited for someone like {him}.",
        "They give {him} a drone for scouting and night vision, taken from Skell Tech's own stores.\n"
        "And a lead: a Skell Tech depot that feeds half the island, guarded badly because nobody believes civilians would dare."
    ],
]

FINALE = [
    [
        "The plan is finished. The cell, the farmers, the baker and the teacher: everyone has a task.\n"
        "Tonight the depot that starved the villages falls.",
        "{He} leads the way through a drainage ditch. No shot is fired until the gate is already open.\n"
        "The guards find out too late that the civilians have learned how to fight.",
        "The haul is bigger than the cell can carry. They load what the villages need\n"
        "and leave the rest in a hidden cache for anyone who fights Skell Tech.",
        "THE DEPOT IS TAKEN. The people eat again.\n"
        "The cell does not disband. Around the fire they give themselves a name:\n"
        "{squad_name}."
    ],
    [
        "The cell has waited for this night for weeks. A cut fence, a looped camera, a lorry with the wrong plates.\n"
        "{He} sits in the front seat and does not look back.",
        "Inside, the shelves are full of what the villages were denied: grain, bandages, tools.\n"
        "An old farmer touches a sack of flour as if it might disappear.",
        "The lorry is full long before the shelves are empty. What remains goes into a cache in the woods,\n"
        "marked with a chalk sign that only fighters against Skell Tech can read.",
        "THE DEPOT IS TAKEN. The people eat again.\n"
        "The cell does not disband. Around the fire they give themselves a name:\n"
        "{squad_name}."
    ],
    [
        "The rebel has no army, only a plan, a few friends and the patience of someone who has already lost everything once.\n"
        "Tonight {he} spends all of it on a single door.",
        "A forged work order, a guard who looks the other way, a night shift that goes home early.\n"
        "By dawn the depot is empty and the doors stand open.",
        "Every family in the valley gets a sack. The rest is hidden under a barn floor,\n"
        "with a note: for whoever keeps fighting.",
        "THE DEPOT IS TAKEN. The people eat again.\n"
        "The cell does not disband. Around the fire they give themselves a name:\n"
        "{squad_name}."
    ],
]

# Motive: shown when switching to the civilian. He has no mission, only a reason (he knows nothing about the acts ahead).
MOTIVE = (
    "WHY THE CIVILIAN?\n"
    "Skell Tech took the will out of him. Then something broke the spell, and he woke up\n"
    "between the people he had been told to ignore: hungry settlements, empty shelves,\n"
    "neighbours who stopped speaking out loud.\n"
    "He has no orders, no squad, no plan. Only a debt to the ones who hid him\n"
    "and the feeling that someone has to do something.\n"
    "YOU CAN fight for them on your own terms. Free what is held, take what is theirs,\n"
    "stay alive. Nobody tells you how far this goes. Perhaps it ends somewhere.\n"
)
