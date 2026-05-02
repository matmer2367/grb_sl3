
lines1 = None
with open("in.txt", "r") as f:
    lines1 = f.readlines()

weapon_info = []



for i in range(lines1.__len__()):
    line1 = lines1[i].replace("\n", "")

    splitted = [t.strip() for t in line1.split(",")]
    if splitted[0] == "":
        continue
    splitted[0] = splitted[0].split(".")[1]
    splitted[1] = splitted[1].replace("\"", "")
    splitted.pop(2)
    splitted.pop(2)
    splitted.pop(2)
    damage = float(splitted[2])
    splitted.pop(2)
    rate = 400
    if splitted == "None":
        rate = float(splitted[2])
    splitted.pop(2)
    splitted.pop(2)
    reload_speed = float(splitted[2])
    splitted.pop(2)
    line1 = "  ".join(splitted)

    strength_value = (damage*rate)/reload_speed if rate != None else (damage*500)/reload_speed
    weapon_info.append((line1, strength_value, int(0.2*strength_value+480)))

#weapon_info.sort(key=lambda line: line[1])

new_lines = [f"# {t[0]}".ljust(40)+f"- {t[1]}".ljust(50)+f"CNTR:{t[2]}\n" for t in weapon_info]

with open("out.txt", "w") as f:
    f.writelines(new_lines)