with open("2026/day03/example.txt", "r") as f:
    lines =[x.strip() for x in f.readlines()]

# Day 03 part 1

squares_count = 0

for side_len in range(1, min(len(lines[0]), len(lines))):
    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[y][x] == ".":
                continue
            try:
                if lines[y][x] == lines[y][x+side_len] == lines[y+side_len][x] == lines[y+side_len][x+side_len]:
                    squares_count += 1
            except IndexError as err:
                pass

print(f"Solution (1): {squares_count}")

# Day 03 part 2

squares_count = 0

for side_len in range(1, min(len(lines[0]), len(lines))):
    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[y][x] == ".":
                continue
            try:
                pass
            except IndexError as err:
                pass

print(f"Solution (2): {squares_count}")