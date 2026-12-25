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

def fill(paragraphs: list, rebel_gender: str, operative_gender: str = "MALE") -> list:
    p = {**pronouns(rebel_gender), **pronouns(operative_gender, "op_")}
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
        "And a lead: somewhere a captured operative is held, one who still remembers the other side."
    ],
    [
        "One of the freed prisoners presses a folded note into {his} hand and says nothing.\n"
        "It holds a place, a time and a word: the old pump house behind the village.",
        "There is a table, a candle and six tired faces. A teacher, a mechanic, a nurse.\n"
        "They ask {him} one question: why did {he} turn {his} back on Skell Tech? {He} answers honestly.",
        "They share what they have: a drone rescued from a wreck and night vision from a stolen crate.\n"
        "And a lead: somewhere a captured operative is held, one who still remembers the other side."
    ],
    [
        "Every outpost {he} frees leaves a trace of gratitude. Bread on a doorstep,\n"
        "a chalk mark on a wall, a child who looks away so that {he} may pass unseen.",
        "Then a woman steps out of a doorway and says {his} name, the real one.\n"
        "She leads {him} through a cellar to a room where the resistance has waited for someone like {him}.",
        "They give {him} a drone for scouting and night vision, taken from Skell Tech's own stores.\n"
        "And a lead: somewhere a captured operative is held, one who still remembers the other side."
    ],
]

FINALE = [
    [
        "The lead was true. In a Skell Tech facility a person is held that everyone calls the operative.\n"
        "The cell, the rebel and the plan {he} built for weeks: tonight it all comes together.",
        "The gates open from inside, a signal at the right second, a door that was not locked well enough.\n"
        "In a cold cell sits a soldier with a face {he} knows too well from every mirror.",
        "Two persons stand face to face, and both understand. One was the weapon, the other the one it forgot.\n"
        "They leave together, through a tunnel the resistance dug, with Skell Tech behind them.",
        "THE OPERATIVE IS FREE.\n"
        "The resistance gives {op_him} a gift for the road: medicine and materials.\n"
        "Now you decide who plays on."
    ],
    [
        "The night is chosen. The cell cuts the power to the east wing for ninety seconds,\n"
        "the time {he} needs to cross the yard {he} has studied for weeks from a rooftop.",
        "Behind a steel door {he} finds the operative, thin and silent, with {op_his} eyes on the floor.\n"
        "Then {op_he} looks up. The same eyes. A different life.",
        "No words are needed. The operative was trained to obey, the rebel learned to refuse.\n"
        "Together they run through a drainage tunnel while the alarm starts far behind them.",
        "THE OPERATIVE IS FREE.\n"
        "At the exit the cell waits with a crate of medicine and materials for {op_him}.\n"
        "Now you decide who plays on."
    ],
    [
        "The rebel has no army, only a plan, a few friends and the patience of someone who has already lost everything once.\n"
        "Tonight {he} spends all of it.",
        "A delivery truck, a forged pass, a guard who looks the other way for a price.\n"
        "Inside, {he} finds the operative strapped to a chair, and {op_he} knows {him} before {he} speaks.",
        "\"They told me you were a traitor,\" says the operative. \"They told me the same about you,\" says the rebel.\n"
        "They leave through the loading dock, past an empty guard post, into the dark.",
        "THE OPERATIVE IS FREE.\n"
        "The resistance gives {op_him} a gift for the road: medicine and materials.\n"
        "Now you decide who plays on."
    ],
]
