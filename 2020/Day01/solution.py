
from pathlib import Path
from time import perf_counter


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = True

EXPECTED_PART_1 = 514579
EXPECTED_PART_2 = 241861950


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

def findSum(data, sum):
    for i in range(len(data)):
        target = sum - data[i]
        if target in data[i:]:
            return data[i] * target
    return None

# ==============================
# PART 1
# ==============================

def part1(data):
    numbers = [int(line) for line in data]
    return findSum(numbers, 2020)

# ==============================
# PART 2
# ==============================

def part2(data):
    numbers = [int(line) for line in data]
    for i in range(len(numbers)):
        answer = findSum(numbers[i:], 2020 - numbers[i])
        if answer: return answer * numbers[i]
    return None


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
