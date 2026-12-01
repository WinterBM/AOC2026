with open("Input_01.txt", "r") as file:
    lines = file.readlines()

lines = [i.rstrip() for i in lines]

# get number of occurrences of each line in the file
num_of_occurrences = {}
for i in lines:
    if i not in num_of_occurrences:
        num_of_occurrences[i] = 0
        for j in lines:
            if j == i:
                num_of_occurrences[i] += 1

# get the top 3 most common lines in the file
top_three = sorted(num_of_occurrences.items(), key=lambda x: x[1], reverse=True)[:3]
product = 1
for i in top_three:
    product *= int(i[0])

print(product)
