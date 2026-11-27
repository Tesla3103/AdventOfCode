
from pathlib import Path
import argparse
import shutil


ROOT = Path(__file__).resolve().parent


def create_day(year, day):
    folder = ROOT / str(year) / f"Day{day:02d}"
    folder.mkdir(parents=True, exist_ok=True)

    solution = folder / "solution.py"

    if not solution.exists():
        shutil.copyfile(ROOT / "template.py", solution)
        print(f"Created: {solution.relative_to(ROOT)}")
    else:
        print("Solution already exists. Keeping existing code.")

    for filename in ["input.txt", "example.txt"]:
        file = folder / filename

        if not file.exists():
            file.touch()
            print(f"Created: {file.relative_to(ROOT)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, nargs="?")

    args = parser.parse_args()

    if args.year < 2015:
        parser.error("Advent of Code started in 2015.")

    max_days = 25 if args.year < 2025 else 12

    if args.day is None:
        for day in range(1, max_days + 1):
            create_day(args.year, day)

    elif 1 <= args.day <= max_days:
        create_day(args.year, args.day)

    else:
        parser.error(f"Day must be between 1 and {max_days}.")