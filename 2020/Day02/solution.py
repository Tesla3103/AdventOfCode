
from pathlib import Path
from time import perf_counter
import re


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 2
EXPECTED_PART_2 = 1


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    ).splitlines()


# ==============================
# PART 1
# ==============================

def part1(data):
    pattern = r"(\d+)-(\d+) ([a-z]): ([a-z]+)"
    counter = 0
    for line in data:
        match = re.fullmatch(pattern, line)
        if match:
            lower, upper, letter, password = match.groups()
            lower = int(lower)
            upper = int(upper) + 1
        counter += 1 if password.count(letter) in range(lower, upper) else 0
    return counter

# ==============================
# PART 2
# ==============================

def part2(data):
    pattern = r"(\d+)-(\d+) ([a-z]): ([a-z]+)"
    counter = 0
    for line in data:
        match = re.fullmatch(pattern, line)
        if match:
            lower, upper, letter, password = match.groups()
            lower = int(lower) - 1
            upper = int(upper) - 1
        counter += 1 if (password[lower] == letter) ^ (password[upper] == letter) else 0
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

    run_part(1, part1, data.copy(), EXPECTED_PART_1)
    run_part(2, part2, data.copy(), EXPECTED_PART_2)
