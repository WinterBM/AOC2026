# Read data
with open("input_01.txt") as f:
    lines = [i.rstrip() for i in f.readlines()]

# num_of_occurences = {}
# for i in lines:
#   if i not in num_of_occurences:
#       num_of_occurences[i] = lines.count(i)

num_of_occurences = {i: lines.count(i) for i in lines}

top_three = sorted(num_of_occurences.items(), key=lambda x: x[1], reverse=True)[:3]
prod = 1
for i in top_three:
    prod *= int(i[0])

print("The most common product is:", prod)

least_three = sorted(num_of_occurences.items(), key=lambda x: x[1])[:3]

prod = 1
for i in least_three:
    prod *= int(i[0])

print("The least common product is:", prod)
