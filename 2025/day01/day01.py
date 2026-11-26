class Dial:
    def __init__(self, start_num):
        self.numbers = [x for x in range(0, 100)]
        self.current_number = start_num

    def rotate(self, num):
        if num == 0: return 0

        direction = -1 if num < 0 else 1
        prev_number = int(self.current_number)
        zero_clicks = 0
        complete_rounds = int(abs(num) / 100)
        num_mod = abs(num) % 100
        zero_clicks += complete_rounds

        self.current_number += num_mod * direction

        if self.current_number > 99:
            zero_clicks += 1
            self.current_number -= 100
        elif self.current_number < 0:
            self.current_number += 100
            if prev_number > 0:
                zero_clicks += 1
        elif self.current_number == 0:
            zero_clicks += 1
        
        return zero_clicks


## Day 1 part 1

with open("2025/day01/input.txt", "r") as f:
    lines = [x.strip() for x in f.readlines()]

password = 0
dial = Dial(50)

for line in lines:
    if line[0] == "R":
        dial.rotate(int(line[1:]))
    elif line[0] == "L":
        dial.rotate(-int(line[1:]))
    if dial.current_number == 0: password += 1

print(f"Password (1): {password}")


## Day 1 part 2

with open("2025/day01/input.txt", "r") as f:
    lines = [x.strip() for x in f.readlines()]

password = 0
dial = Dial(50)

for line in lines:
    if line[0] == "R":
        password += dial.rotate(int(line[1:]))
    elif line[0] == "L":
        password += dial.rotate(-int(line[1:]))

print(f"Password (2): {password}")