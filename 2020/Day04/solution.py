
from pathlib import Path
from time import perf_counter
import re


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 2
EXPECTED_PART_2 = None


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    )

REQUIRED = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
OPTIONAL = {"cid"}

# ==============================
# PART 1
# ==============================

def part1(data):
    newData = [x.replace('\n', ' ').split(' ') for x in data.split('\n\n')]
    counter = 0
    for line in newData:
        fields = set([x[:3] for x in line])
        counter += 1 if len(fields) == len(line) and fields.difference(OPTIONAL) == REQUIRED else 0
    return counter


# ==============================
# PART 2
# ==============================

def part2(data):
    newData = [x.replace('\n', ' ').split(' ') for x in data.split('\n\n')]
    counter = 0
    pattern = r"byr:(\d{4}) (?:cid:.+ )?ecl:(?:amb|blu|brn|gry|grn|hzl|oth) eyr:(\d{4}) hcl:#[a-f0-9]{6} hgt:(\d+)(cm|in) iyr:(\d{4}) pid:\d{9}"
    for line in newData:
        fields = set([x[:3] for x in line])
        if len(fields) == len(line) and fields.difference(OPTIONAL) == REQUIRED:
            text = ' '.join(sorted(line))
            match = re.fullmatch(pattern, text)
            if match:
                birth, exp, height, unit, issue = match.groups()
                valid = all([
                    1920 <= int(birth) <= 2002,
                    2020 <= int(exp) <= 2030,
                    2010 <= int(issue) <= 2020,
                    (150 <= int(height) <= 193 and unit == 'cm') or (59 <= int(height) <= 76 and unit == 'in')
                ])
                counter += 1 if valid else 0
    return counter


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
