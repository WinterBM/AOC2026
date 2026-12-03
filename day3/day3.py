with open("input_03.txt") as f:
    input = [i.rstrip() for i in f]


num_of_squares = 0
# identify tree
for i, line in enumerate(input):
    for j, e in enumerate(line):
        if e == "#":
            d = 0
            # identify squares
            for k, e0 in enumerate(line[j:]):
                if (
                    e0 == "#"
                    and 0 < k
                    and i + k < len(input)
                    and j + k < len(line)
                    and input[i + k][j] == "#"
                    and input[i + k][j + k] == "#"
                ):
                    num_of_squares += 1

print(num_of_squares)
