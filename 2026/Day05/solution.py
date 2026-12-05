
from pathlib import Path
from time import perf_counter
import re
from itertools import product


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 4268
EXPECTED_PART_2 = None


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    )

# ==============================
# HELPER FUNCTIONS
# ==============================

def add(cur, num):
    return 10*cur + num

def multiply(cur, num):
    return cur * num

def divide(cur, num):
    return cur // num

def octal(cur, foo):
    return int(format(cur, "o"))

def bksp(cur, foo):
    return cur // 10

def replace(cur, arr):
    cur = str(cur)
    return int(cur.replace(arr[0], arr[1]))

# ==============================
# PART 1
# ==============================

def part1(data):
    strings = re.findall(r"(?:\[(.*?)\])", data)
    funcs = []
    for raw in strings:
        if raw.isdigit(): funcs.append([add, int(raw)])
        elif raw[0] == '*': funcs.append([multiply, int(raw[1:])])
        elif raw[0] == '/': funcs.append([divide, int(raw[1:])])
        elif raw == 'oct': funcs.append([octal, None])
        elif raw == 'bksp': funcs.append([bksp, None])
        else:
            nums = [replace]
            nums.append(raw.split('->'))
            funcs.append(nums)
    results = set()
    results.add(0)
    for i in range(3):
        for combi in product(funcs, repeat=i+1):
            cur = 0
            for func in combi:
                # print(f"Processing operations {func[0]} on {cur}")
                cur = func[0](cur, func[1])
                # print(f"New current is {cur}")
            results.add(cur)
            # print(f"Added {cur} to {results}")
            # print('-------------------------')
    return sum(results)


# ==============================
# PART 2
# ==============================

def part2(data):
    strings = re.findall(r"(?:\[(.*?)\])", data)
    funcs = []
    for raw in strings:
        if raw.isdigit(): funcs.append([add, int(raw)])
        elif raw[0] == '*': funcs.append([multiply, int(raw[1:])])
        elif raw[0] == '/': funcs.append([divide, int(raw[1:])])
        elif raw == 'oct': funcs.append([octal, None])
        elif raw == 'bksp': funcs.append([bksp, None])
        else:
            nums = [replace]
            nums.append(raw.split('->'))
            funcs.append(nums)
    results = set()
    results.add(0)
    hasIncreased = True
    while hasIncreased:
        hasIncreased = False
        startLen = len(results)
        toBeAdded = set()
        for input in results:
            for func in funcs:
                temp = func[0](input, func[1])
                if temp < 100000: toBeAdded.add(temp)
        results = results.union(toBeAdded)
        hasIncreased = True if len(results) > startLen else False
    return sum(results)


# ==============================
# EXECUTION
# ==============================

def run_part(number, function, data, expected):
    start = perf_counter()
    result = function(data)
    elapsed = perf_counter() - start

    print(f"Part {number}: {result}")
    print(f"Time: {elapsed * 1000:.3f} ms")

    if TEST_MODE and expected is not None:
        if result == expected:
            print("TEST PASSED")
        else:
            print(f"TEST FAILED - Expected: {expected}")

    print()


if __name__ == "__main__":
    data = read_input()

    print("=" * 35)
    print("EXAMPLE INPUT" if TEST_MODE else "PUZZLE INPUT")
    print("=" * 35)

    run_part(1, part1, data, EXPECTED_PART_1)
    run_part(2, part2, data, EXPECTED_PART_2)
