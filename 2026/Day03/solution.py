
from pathlib import Path
from time import perf_counter
import re


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 5
EXPECTED_PART_2 = 196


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
    pairs = []
    for line in data:
        trees = [match.start() for match in re.finditer('#', line)]
        pairs.append([(trees[i], trees[j]) for i in range(len(trees)) for j in range(i + 1, len(trees))])
    counter = 0
    for i in range(len(pairs)):
        for pair in pairs[i]:
            ydiff = pair[1] - pair[0]
            counter += 1 if i + ydiff < len(pairs) and pair in pairs[i+ydiff] else 0
    return counter

# ==============================
# PART 2
# ==============================

def part2(data):
    height, width = len(data), len(data[0])
    trees = []
    for i in range(height):
        coord = [match.start() for match in re.finditer('#', data[i])]
        trees.extend([(i, x) for x in coord])
    counter = 0
    for i in range(len(trees)):
        for j in range(i+1, len(trees)):
            topLeft, topRight = trees[i], trees[j]
            ydiff, xdiff = topRight[0] - topLeft[0], topRight[1] - topLeft[1]
            # Determine if the resulting square would even be in range:
            if topRight[0] + xdiff < height and topLeft[1] - ydiff >= 0:
                # Build other corners
                bottomRight, bottomLeft = (topRight[0] + xdiff, topRight[1] - ydiff), (topLeft[0] + xdiff, topLeft[1] - ydiff)
                # counter += 1 if bottomRight in trees and bottomLeft in trees else 0
                if bottomRight in trees and bottomLeft in trees:
                    counter += 1
                    # print(f"Square found at {topLeft}, {topRight}, {bottomLeft} and {bottomRight}")
    return counter/2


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
