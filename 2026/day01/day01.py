with open("2026/day01/input.txt", "r") as f:
    lines = [x.strip() for x in f.readlines()] 

# Day 01 part 1

items = {}

for line in lines:
    if line in items.keys():
        items[line] += 1
    else:
        items[line] = 1

items_list = [(k, items[k]) for k in items.keys()]
items_list.sort(key = lambda x: x[1], reverse=True)

print(f"Solution (1)= {int(items_list[0][0]) * int(items_list[1][0]) * int(items_list[2][0])}")

# Day 01 part 2

print(f"Solution (2)= {int(items_list[-1][0]) * int(items_list[-2][0]) * int(items_list[-3][0])}")