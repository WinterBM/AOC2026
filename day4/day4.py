with open("test.txt") as f:
    lines = [i.rstrip() for i in f]

num_of_instructions = 0
for line in lines:
    line.replace("?", "0")
    for s in line:
        print("test")
