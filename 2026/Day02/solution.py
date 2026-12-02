
from pathlib import Path
from time import perf_counter


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 16
EXPECTED_PART_2 = 55


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    )


# ==============================
# PART 1
# ==============================

def part1(data):
    ORDER = 'roygbv'
    robotPos = 0
    for inst in data:
        pos = ORDER.find(inst)
        step = (pos - robotPos) % 6
        robotPos += step if step else 6
    return robotPos


# ==============================
# PART 2
# ==============================

def part2(data):
    ORDER = 'roygbv'
    return sum([len(ORDER) * data.count(x) for x in ORDER]) - len(ORDER) + 1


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
