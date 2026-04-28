
lines1 = None
lines2 = None

with open("in.txt", "r") as f:
    lines1 = f.readlines()

with open("in2.txt", "r") as f:
    lines2 = f.readlines()

new_lines = []

for i in range(lines1.__len__()):
    line1 = lines1[i].replace("\n", "")
    line1 = line1.split(" = ")[0]

    if i >= lines2.__len__():
        continue
    line2 = lines2[i].replace("\n", "")
    new_lines.append(line1.ljust(50)+line2+"\n")

with open("out.txt", "w") as f:
    f.writelines(new_lines)