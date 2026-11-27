
from pathlib import Path
from time import perf_counter
import math


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = True

EXPECTED_PART_1 = 7
EXPECTED_PART_2 = 336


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

def countSlope(data, xstep, ystep):
    counter = 0
    xpos = 0
    width = len(data[0])
    for ypos in range(0, len(data), ystep):
        counter += 1 if data[ypos][xpos] == '#' else 0
        xpos = (xpos + xstep) % width
    return counter

# ==============================
# PART 1
# ==============================

def part1(data):
    return countSlope(data, 3, 1)

# ==============================
# PART 2
# ==============================

def part2(data):
    return countSlope(data, 1, 1) * countSlope(data, 3, 1) * countSlope(data, 5, 1) * countSlope(data, 7, 1) * countSlope(data, 1, 2)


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
