with open("input_05.txt") as f:
    buttons = f.readlines()[0].rstrip().split(" ")

buttons = [i.strip("[]") for i in buttons]


# buttons = ["9", "*9", "/2", "1->9", "oct", "bksp"]


def press(value, button):
    if len(button) == 1:
        if value == 0:
            value = int(button)
        else:
            value = int(str(value) + button)
    if button[0] == "*":
        value *= int(button[1])
    if button[0] == "/":
        value //= int(button[1])
    if len(button) == 4 and button[1] == "-":
        value = int(str(value).replace(button[0], button[-1]))
    if button == "oct":
        value = int(oct(value)[2:])
    if button == "bksp":
        if value < 10:
            value = 0
        else:
            value = int(str(value)[:-1])
    return value


sums = []
for i in buttons:
    value = 0
    value = press(value, i)
    if value not in sums:
        sums.append(value)
    for j in buttons:
        value = 0
        value = press(value, i)
        value = press(value, j)
        if value not in sums:
            sums.append(value)
        for k in buttons:
            value = 0
            value = press(value, i)
            value = press(value, j)
            value = press(value, k)
            if value not in sums:
                sums.append(value)

print(sum(sums))
v = 0
v = press(v, "9")
print(v)
v = press(v, "oct")
print(v)
v = press(v, "bksp")
