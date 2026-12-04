
from pathlib import Path
from time import perf_counter


# ==============================
# CONFIGURATION
# ==============================

TEST_MODE = False

EXPECTED_PART_1 = 16
EXPECTED_PART_2 = None


# ==============================
# INPUT
# ==============================

def read_input():
    filename = "example.txt" if TEST_MODE else "input.txt"
    return Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    ).splitlines()


def findShortest(line):
 # determine minimal amount of characters)
    chars = set(line)
    chars.discard('?')
    length = max(len(chars),1)
    while True:
        testSeq = ['?'] * length
        # analyze string; if char found, fit in proper space if possible
        for i in range(len(line)):
            if line[i] != '?':
                seqPos = i % length
                # print(f"Found {line[i]} in {line}")
                if testSeq[seqPos] == '?':
                    testSeq[seqPos] = line[i]
                elif testSeq[seqPos] == line[i]: pass
                else:
                    length += 1
                    break
        else:
            break
    return length
# ==============================
# PART 1
# ==============================

def part1(data):
    counter = 0
    for line in data:
        counter += findShortest(line)
    return counter


# ==============================
# PART 2
# ==============================

def part2(data):
    return findShortest(''.join(data))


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
