
lines = None
start_num = 0

with open("in.txt", "r") as f:
    lines = f.readlines()

new_lines = []
skipped_lines = 0

for i in range(lines.__len__()):
    if lines[i] == "\n":
        new_lines.append("\n")
        skipped_lines += 1
        continue
    line = lines[i].removesuffix("\n")
    sub_i = line.find(" = ")
    if sub_i != -1:
        line = line[:sub_i]
    new_lines.append(f"{line} = {i+start_num-skipped_lines}\n")

with open("out.txt", "w") as f:
    f.writelines(new_lines)