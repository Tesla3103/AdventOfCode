
from pathlib import Path
from time import perf_counter
import re


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = True

EXPECTED_PART_1 = 4
EXPECTED_PART_2 = 32


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    ).splitlines()

# ==============================
# HELPER FUNCTIONS
# ==============================

def bagsInBag(bag, data):
    return 1 if data[bag] == [] else sum(int(x[0])*bagsInBag(x[1], data) for x in data[bag])
    
# ==============================
# PART 1
# ==============================

def part1(data):
    newData = []
    for line in data:
        initial = re.fullmatch(r"(.+) bags contain (.+).", line)
        newLine = [initial.groups()[0]]
        newLine.extend(re.findall(r"(?:\d+) (.*?) bags?", initial.groups()[1]))
        newData.append(newLine)
    # initial pass: remove one-liners
    rules = [x for x in newData if len(x) > 1]
    containers = set()
    changed = ['shiny gold']
    while(len(changed) > 0):
        containers.update(changed)
        changed = list()
        rules = [x for x in rules if x[0] not in containers]
        for rule in rules:
            for container in containers:
                if container in rule[1:]:
                    changed.append(rule[0])

    return len(containers)-1


# ==============================
# PART 2
# ==============================

def part2(data):
    newData = []
    for line in data:
        initial = re.fullmatch(r"(.+) bags contain (.+).", line)
        newLine = [initial.groups()[0]]
        newLine.extend(re.findall(r"(\d+) (.*?) bags?", initial.groups()[1]))
        newData.append(newLine)
    orgData = {x[0]: x[1:] for x in newData}
    return bagsInBag('shiny gold', orgData)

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

    run_part(1, part1, data.copy(), EXPECTED_PART_1)
    run_part(2, part2, data.copy(), EXPECTED_PART_2)
