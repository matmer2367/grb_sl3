class ENEMYTYPES:
    RIFLEMAN = 0
    HEAVY = 1
    BREACHER = 2
    SNIPER = 3
    RADIO_OPERATOR = 4
    DRONE_OPERATOR = 5
    ROCKET_GUNNER = 6
    BAG_MAN = 7
    SUPPORT_UNIT = 8
    COMMANDER = 9
    WOLF_RIFLEMAN = 10
    WOLF_BREACHER = 11

    string_names = {
        RIFLEMAN: "RIFLEMAN",
        HEAVY: "HEAVY",
        BREACHER: "BREACHER",
        SNIPER: "SNIPER",
        RADIO_OPERATOR: "RADIO OPERATOR",
        DRONE_OPERATOR: "DRONE OPERATOR",
        ROCKET_GUNNER: "ROCKET GUNNER",
        BAG_MAN: "BAG MAN",
        SUPPORT_UNIT: "SUPPORT UNIT",
        COMMANDER: "COMMANDER",
        WOLF_RIFLEMAN: "WOLF RIFLEMAN",
        WOLF_BREACHER: "WOLF BREACHER"
    }

    # RADNOM (MIN, MAX)
    amount_per_lvl = {
        BREACHER: (1,5),
        RADIO_OPERATOR: (4,6),
        DRONE_OPERATOR: (1,6),
        BAG_MAN: (1,10),
        SUPPORT_UNIT: (1,20),
        COMMANDER: (3,20)
    }

    lvl_modificator = {
        BREACHER: 2,
        RADIO_OPERATOR: 3,
        DRONE_OPERATOR: 1.4,
        BAG_MAN: 0.4,
        SUPPORT_UNIT: 0.1,
        COMMANDER: 5
    }

    credits_per_arrest = {
        BREACHER: 500,
        RADIO_OPERATOR: 600,
        DRONE_OPERATOR: 780,
        BAG_MAN: 1500,
        SUPPORT_UNIT: 1700,
        COMMANDER: 760
    }

    credits_per_kill = {
        BREACHER: 30,
        RADIO_OPERATOR: 80,
        DRONE_OPERATOR: 190,
        BAG_MAN: 200,
        SUPPORT_UNIT: 150,
        COMMANDER: 10
    }