class TASKTYPES:
    ARREST = 0
    KILL = 1
    FIND_SHELTER = 2

    LAST_TASK_TYPE_ID = FIND_SHELTER

    includes_enemy_type = {
        ARREST: True,
        KILL: True,
        FIND_SHELTER: False
    }

    includes_amount = {
        ARREST: True,
        KILL: True,
        FIND_SHELTER: False
    }

    string_names = {
        ARREST: "ARREST",
        KILL: "KILL",
        FIND_SHELTER: "FIND SHELTER"
    }

    rand_gen_weight = {
        ARREST: 6,
        KILL: 2,
        FIND_SHELTER: 2
    }

    rand_gen_weight_per_lvl = {
        ARREST: 1.2,
        KILL: 6,
        FIND_SHELTER: 0.45
    }

    shelter_base_score_reward = 10
    shelter_score_lvl_modificator = 1.45

    task_text = {
        ARREST: "$1x ARREST $2",
        KILL: "$1x KILL $2",
        FIND_SHELTER: "FIND SHELTER"
    }

    string_description = {
        ARREST: "You take out the described enemy and transport it to the next biwak station",
        KILL: "You kill the described enemy and report kill",
        FIND_SHELTER: "You search for a shelter in region that can be habitabile (has bed, has no corpses inside). You inform the central that it is save to sleep here and report its coordinate."
    }