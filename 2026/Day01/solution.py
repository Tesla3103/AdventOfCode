
from pathlib import Path
from time import perf_counter
import math


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 186276
EXPECTED_PART_2 = 193050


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
    counts = sorted([(int(x), int(data.count(x))) for x in set(data)], key=lambda x: x[1], reverse=True)
    return math.prod([x[0] for x in counts][0:3])


# ==============================
# PART 2
# ==============================

def part2(data):
    counts = sorted([(int(x), int(data.count(x))) for x in set(data)], key=lambda x: x[1])
    return math.prod([x[0] for x in counts][0:3])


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
