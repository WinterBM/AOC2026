with open("input_02.txt") as f:
    program = f.readlines()[0].rstrip()

waypoints = "roygbv"
distance = 0
pos = 0
last = ""
for i in program:
    if last == i:
        distance += len(waypoints)
    while waypoints[pos] != i:
        pos += 1
        pos %= len(waypoints)
        distance += 1
    print(waypoints[pos], distance)
    last = i

print(distance)
