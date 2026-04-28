
lines = None

with open("in.txt", "r") as f:
    lines = f.readlines()

new_lines = []

new_lines.append("data = [\n")
for line in lines:
    line = line.removesuffix("\n")
    sub_i = line.find(" = ")
    if sub_i != -1:
        line = line[:sub_i]

    line = line.removeprefix("GENDER_")
    line = line.removeprefix("CLOTHING_COLOR_")
    line = line.removeprefix("FACE_")
    line = line.removeprefix("EYECOLOR_")
    line = line.removeprefix("HAIR_")
    line = line.removeprefix("FACIAL_HAIR_")
    line = line.removeprefix("HAIR_COLOR_")
    line = line.removeprefix("FACIAL_DETAILS_")
    line = line.removeprefix("FACIAL_PAINT_")
    line = line.removeprefix("LEFT_ARM_TATTOO_")
    line = line.removeprefix("RIGHT_ARM_TATTOO_")
    line = line.removeprefix("HEAD_PROTECTION_")
    line = line.removeprefix("VESTS_")
    line = line.removeprefix("HANDS_")
    line = line.removeprefix("PANTS_")
    line = line.removeprefix("SHOES_")
    line = line.removeprefix("HEADSET_")
    line = line.removeprefix("GLASSES_")
    line = line.removeprefix("BACKPACK_")
    line = line.removeprefix("TOP_")
    line = line.removeprefix("FACEMASK_")
    line = line.removeprefix("PATCHES_")
    line = line.removeprefix("NVG_")
    line = line.removeprefix("CQC_")
    
    line = line.replace("_", " ")
    line = line.lower()

    line = f"\"{line}\""

    print(line)
    new_lines.append("\t"+line+",\n")
new_lines.append("]")

with open("out.txt", "w") as f:
    f.writelines(new_lines)