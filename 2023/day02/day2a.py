import re

with open('2023/day02/input.txt') as f:
    lines = [x.strip() for x in f.readlines()]

total = 0
ball_counts = dict()

for line in lines:
    div1 = line.split(": ")
    div2 = div1[1].split("; ")

    match_id = re.search(r"^Game (\d+)", div1[0]).group(1)
    ball_counts[match_id] = dict()
    for group in div2:
        color_match = re.search(r"(?:(\d+) (\bred\b|\bgreen\b|\bblue\b))(?:, (?:(\d+) (\bred\b|\bgreen\b|\bblue\b)))*", group)
        curs = 1
        while True:
            try:
                amount = color_match.group(curs)
                color = color_match.group(curs+1)

                if color not in ball_counts[match_id].keys() or int(amount) > ball_counts[match_id][color]:
                    ball_counts[match_id][color] = int(amount)

                curs += 2
            except:
                break
    
    if ("red" not in ball_counts[match_id].keys() or ball_counts[match_id]["red"] <= 12) and ("green" not in ball_counts[match_id].keys() or ball_counts[match_id]["green"] <= 13) and ("blue" not in ball_counts[match_id].keys() or ball_counts[match_id]["blue"] <= 14):
        total += int(match_id)

print(f"Result: {total}")