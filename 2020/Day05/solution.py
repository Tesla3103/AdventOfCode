
from pathlib import Path
from time import perf_counter


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = None
EXPECTED_PART_2 = None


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
    max = 0
    for line in data:
        seatID = 8*int(line[:7].replace('F','0').replace('B','1'), 2) + int(line[7:10].replace('L','0').replace('R','1'),2)
        if seatID > max: max = seatID
    return max


# ==============================
# PART 2
# ==============================

def part2(data):
    seats = sorted([8*int(line[:7].replace('F','0').replace('B','1'), 2) + int(line[7:10].replace('L','0').replace('R','1'),2) for line in data])
    for i in range(len(seats)):
        if seats[i+1] == seats[i] + 2: return seats[i] + 1
    return "You dumbass"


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
