class Navigator:
    def __init__(self):
        self.steps = ["r", "o", "y", "g", "b", "v"]
        self.colors = {
            "r" : 0,
            "o" : 1,
            "y" : 2,
            "g" : 3,
            "b" : 4,
            "v" : 5
        }
        self.cursor = 0

    def go_to(self, next_color):
        steps = self.distance(self.steps[self.cursor], next_color)

        for x in range(0, len(self.steps)):
            if next_color == self.steps[x]:
                self.cursor = x
            
        return steps

    def distance(self, a, b):
        if self.colors[b] > self.colors[a]:
            dist = self.colors[b] - self.colors[a]
        else:
            dist = 6 - (self.colors[a] - self.colors[b])
        return dist

    def get_current_color(self):
        return self.steps[self.cursor]

with open("2026/day02/input.txt", "r") as f:
    lines = [x.strip() for x in f.readlines()]

# Day 02 part 1

instructions = list(lines[0])
navi = Navigator()
steps_done = 0

for comm in instructions:
    steps_done += navi.go_to(comm)

print(f"Solution (1): {steps_done}")

# Day 02 part 2

navi2 = Navigator()
new_instructions = []
steps_done = 0

instr_dict = {}
for comm in instructions:
    if comm in instr_dict.keys():
        instr_dict[comm] += 1
    else:
        instr_dict[comm] = 1

while len(new_instructions) < len(instructions):
    max_dist = None
    best_color = None
    for color in instr_dict.keys():
        if instr_dict[color] <= 0:
            continue
        elif (max_dist==None and best_color==None) or (navi2.distance(navi2.get_current_color(), color) > max_dist):
            max_dist = navi2.distance(navi2.get_current_color(), color)
            best_color = color
    steps_done += navi2.go_to(best_color)
    instr_dict[best_color] -= 1
    new_instructions.append(best_color)

print(f"Solution (2): {steps_done}")