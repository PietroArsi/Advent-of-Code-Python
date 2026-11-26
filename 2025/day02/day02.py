import itertools

class IDFinder:
    def __init__(self):
        self.cache = {} # invalid ids in memory
    
    def find_invalid_ids(self, a, b):
        result = []

        for num in range(a, b+1):
            if num in self.cache.keys():
                if self.cache[num]:
                    result.append(num)
                else:
                    continue
            else:
                if self.is_invalid(num):
                    self.cache[num] = True
                    result.append(num)
                else:
                    self.cache[num] = False

        return result

    def is_invalid(self, num):
        num_str = str(num)

        if len(num_str) % 2 != 0:
            return False

        split_point = int(len(num_str)/2)
        
        return num_str[0:split_point] == num_str[split_point:]

    def get_invalid_ids(self):
        return [x for x in self.cache.keys() if self.cache[x]]

class IDFinder2:
    def __init__(self):
        self.cache = {} # invalid ids in memory
    
    def find_invalid_ids(self, a, b):
        result = []

        for num in range(a, b+1):
            if num in self.cache.keys():
                if self.cache[num]:
                    result.append(num)
                else:
                    continue
            else:
                if self.is_invalid(num):
                    self.cache[num] = True
                    result.append(num)
                else:
                    self.cache[num] = False

        return result

    def is_invalid(self, num):
        num_str = str(num)

        for split_step in range(1, int(len(num_str)/2)+1):
            if len(num_str) % split_step != 0:
                continue
            
            splitted_numbers = [int(num_str[x:x+split_step]) for x in range(0, len(num_str), split_step)]
            if len(set(splitted_numbers)) == 1:
                return True
        
        return False

    def get_invalid_ids(self):
        return [x for x in self.cache.keys() if self.cache[x]]

with open("2025/day02/input.txt") as f:
    lines = [x.strip() for x in f.readlines()]

ranges = [(int(x.split("-")[0]), int(x.split("-")[1])) for x in lines[0].split(",")]

# Day 02 part 1

id_finder = IDFinder()

for r in ranges:
    r_start = r[0]
    r_stop = r[1]

    id_finder.find_invalid_ids(r_start, r_stop)

print(f"Solution (1): {sum(id_finder.get_invalid_ids())}")

# Day 02 part 2

id_finder = IDFinder2()

for r in ranges:
    r_start = r[0]
    r_stop = r[1]

    id_finder.find_invalid_ids(r_start, r_stop)

print(f"Solution (2): {sum(id_finder.get_invalid_ids())}")